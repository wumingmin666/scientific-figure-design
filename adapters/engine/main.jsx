/* Scientific Figure Design shared Illustrator engine.
 * ExtendScript/ES3-compatible by design. Both native and MCP adapters call this file.
 * Required globals: SFD_SPEC_PATH, SFD_OUTPUT_PATH. Optional: SFD_ALLOW_OVERWRITE.
 */
(function () {
    function readText(path) {
        var f = new File(path);
        if (!f.exists) { throw new Error("File not found: " + path); }
        f.encoding = "UTF-8";
        if (!f.open("r")) { throw new Error("Cannot open: " + path); }
        var value = f.read();
        f.close();
        return value;
    }

    function parseJson(text) {
        if (typeof JSON !== "undefined" && JSON.parse) { return JSON.parse(text); }
        return eval("(" + text + ")"); // Fallback for old ExtendScript; input must be schema-validated JSON.
    }

    function quote(value) {
        return '"' + String(value).replace(/\\/g, "\\\\").replace(/"/g, '\\"').replace(/\r/g, "\\r").replace(/\n/g, "\\n") + '"';
    }

    function stringify(value) {
        var i, items;
        if (value === null) { return "null"; }
        if (typeof value === "string") { return quote(value); }
        if (typeof value === "number" || typeof value === "boolean") { return String(value); }
        if (value instanceof Array) {
            items = [];
            for (i = 0; i < value.length; i += 1) { items.push(stringify(value[i])); }
            return "[" + items.join(",") + "]";
        }
        items = [];
        for (i in value) {
            if (value.hasOwnProperty(i) && typeof value[i] !== "undefined") { items.push(quote(i) + ":" + stringify(value[i])); }
        }
        return "{" + items.join(",") + "}";
    }

    function unitFactor(units) {
        if (units === "mm") { return 72 / 25.4; }
        return 1; // Illustrator treats document px as points for this deterministic engine.
    }

    function hexColor(hex) {
        var value = String(hex || "#000000").replace("#", "");
        if (value.length === 3) { value = value.charAt(0) + value.charAt(0) + value.charAt(1) + value.charAt(1) + value.charAt(2) + value.charAt(2); }
        var c = new RGBColor();
        c.red = parseInt(value.substr(0, 2), 16);
        c.green = parseInt(value.substr(2, 2), 16);
        c.blue = parseInt(value.substr(4, 2), 16);
        return c;
    }

    function token(spec, group, name, fallback) {
        if (spec.tokens && spec.tokens[group] && spec.tokens[group][name] !== undefined) { return spec.tokens[group][name]; }
        return fallback;
    }

    function applyStyle(item, style, spec) {
        style = style || {};
        if (item.filled !== undefined) {
            if (style.fill === null || style.fill === "none") { item.filled = false; }
            else {
                item.filled = true;
                item.fillColor = hexColor(style.fill || token(spec, "colors", style.fill_token || "primary", "#DCE7F7"));
            }
        }
        if (item.stroked !== undefined) {
            if (style.stroke === null || style.stroke === "none") { item.stroked = false; }
            else {
                item.stroked = true;
                item.strokeColor = hexColor(style.stroke || token(spec, "colors", style.stroke_token || "text", "#1F2937"));
                item.strokeWidth = Number(style.stroke_width || token(spec, "strokes", style.stroke_width_token || "default_pt", 0.75));
            }
        }
        if (style.opacity !== undefined) { item.opacity = Number(style.opacity); }
    }

    function findLayer(doc, layerMap, id) {
        if (layerMap[id]) { return layerMap[id]; }
        return doc.activeLayer;
    }

    function resolveProjectPath(path, projectRoot) {
        if (/^[A-Za-z]:[\\\\/]/.test(path) || /^\\\\\\\\/.test(path) || /^\//.test(path)) { return path; }
        return projectRoot + "/" + path;
    }

    function ensureParent(path) {
        var file = new File(path);
        if (!file.parent.exists && !file.parent.create()) { throw new Error("Cannot create output directory: " + file.parent.fsName); }
        return file;
    }

    function makeObject(doc, spec, model, layer, factor, docHeight, assets, projectRoot, warnings) {
        var b = model.bounds;
        var left = b.x * factor;
        var top = docHeight - (b.y * factor);
        var width = b.width * factor;
        var height = b.height * factor;
        var item = null;
        if (model.type === "rectangle") {
            item = layer.pathItems.rectangle(top, left, width, height);
        } else if (model.type === "rounded_rectangle") {
            var radius = Number((model.style && model.style.radius) || 6) * factor;
            item = layer.pathItems.roundedRectangle(top, left, width, height, radius, radius);
        } else if (model.type === "ellipse") {
            item = layer.pathItems.ellipse(top, left, width, height);
        } else if (model.type === "text") {
            var textAnchorX = left;
            if (model.text_layout && model.text_layout.horizontal_alignment === "center") { textAnchorX = left + (width / 2); }
            else if (model.text_layout && model.text_layout.horizontal_alignment === "right") { textAnchorX = left + width; }
            item = layer.textFrames.pointText([textAnchorX, top]);
            item.contents = model.content || "";
            item.textRange.characterAttributes.size = Number((model.style && model.style.font_size) || token(spec, "typography", "body_pt", 8));
            var family = (model.style && model.style.font_family) || token(spec, "typography", "family", null);
            if (family) {
                try { item.textRange.characterAttributes.textFont = app.textFonts.getByName(family); }
                catch (fontError) { warnings.push("Font unavailable for " + model.id + ": " + family); }
            }
            item.textRange.characterAttributes.fillColor = hexColor((model.style && model.style.fill) || token(spec, "colors", "text", "#1F2937"));
            if (model.text_layout) {
                if (model.text_layout.horizontal_alignment === "center") { item.textRange.paragraphAttributes.justification = Justification.CENTER; }
                else if (model.text_layout.horizontal_alignment === "right") { item.textRange.paragraphAttributes.justification = Justification.RIGHT; }
                else if (model.text_layout.horizontal_alignment === "left") { item.textRange.paragraphAttributes.justification = Justification.LEFT; }
                if (model.text_layout.orientation !== "horizontal") { warnings.push("Text " + model.id + " requires Huatu native " + model.text_layout.orientation + " construction; base engine created horizontal point text."); }
                if (model.text_layout.vertical_alignment === "middle" && model.text_layout.visual_center_target_id) { warnings.push("Text " + model.id + " requires post-render visible-bounds centering against " + model.text_layout.visual_center_target_id + "; no blind baseline shift was applied."); }
            } else {
                warnings.push("Text " + model.id + " has no explicit text_layout; Illustrator default alignment was preserved.");
            }
        } else if (model.type === "placed_raster") {
            var asset = assets[model.asset_id];
            if (!asset) { throw new Error("Missing asset definition for " + model.id + ": " + model.asset_id); }
            var sourceFile = new File(resolveProjectPath(asset.path, projectRoot));
            if (!sourceFile.exists) { throw new Error("Placed asset not found: " + asset.path); }
            item = layer.placedItems.add();
            item.file = sourceFile;
            item.position = [left, top];
            item.width = width;
            item.height = height;
        } else if (model.type === "group" || model.type === "component") {
            item = layer.groupItems.add();
            warnings.push("Created empty group placeholder for " + model.id + "; component expansion was not provided.");
        } else {
            warnings.push("Unsupported object type skipped: " + model.type + " (" + model.id + ")");
            return null;
        }
        item.name = model.id;
        applyStyle(item, model.style, spec);
        return item;
    }

    function portPoint(model, portName, factor, docHeight) {
        var b = model.bounds;
        var rel = (model.ports && model.ports[portName]) || [0.5, 0.5];
        return [(b.x + b.width * Number(rel[0])) * factor, docHeight - ((b.y + b.height * Number(rel[1])) * factor)];
    }

    function createConnector(conn, objectModels, layer, factor, docHeight, spec, warnings) {
        var sourceModel = objectModels[conn.source.object_id];
        var targetModel = objectModels[conn.target.object_id];
        if (!sourceModel || !targetModel) { warnings.push("Connector endpoint missing: " + conn.id); return null; }
        var start = portPoint(sourceModel, conn.source.port, factor, docHeight);
        var end = portPoint(targetModel, conn.target.port, factor, docHeight);
        var path = layer.pathItems.add();
        path.name = conn.id;
        path.setEntirePath([start, end]);
        path.filled = false;
        path.stroked = true;
        path.strokeColor = hexColor((conn.style && conn.style.stroke) || token(spec, "colors", "text", "#1F2937"));
        path.strokeWidth = Number((conn.style && conn.style.stroke_width) || token(spec, "strokes", "default_pt", 0.75));
        if (conn.routing !== "straight") { warnings.push("Connector " + conn.id + " rendered straight; advanced routing requires pre-resolved path points."); }
        if (conn.directed) { warnings.push("Connector " + conn.id + " is directed; base engine does not add arrowheads in all Illustrator versions."); }
        return path;
    }

    function exportArtifacts(doc, exportsList, projectRoot, warnings) {
        var i, target, file, options, duplicate;
        for (i = 0; i < exportsList.length; i += 1) {
            target = exportsList[i];
            if (target.format === "AI") { continue; }
            file = ensureParent(resolveProjectPath(target.path, projectRoot));
            if (target.format === "PNG") {
                options = new ExportOptionsPNG24();
                options.antiAliasing = true;
                options.transparency = target.transparent === true;
                options.artBoardClipping = true;
                options.horizontalScale = Number(target.dpi || 72) / 72 * 100;
                options.verticalScale = Number(target.dpi || 72) / 72 * 100;
                doc.exportFile(file, ExportType.PNG24, options);
            } else if (target.format === "SVG") {
                options = new ExportOptionsSVG();
                options.embedRasterImages = true;
                doc.exportFile(file, ExportType.SVG, options);
            } else if (target.format === "PDF") {
                duplicate = doc.duplicate();
                options = new PDFSaveOptions();
                options.preserveEditability = true;
                duplicate.saveAs(file, options);
                duplicate.close(SaveOptions.DONOTSAVECHANGES);
            } else {
                warnings.push("Export format not implemented by base engine: " + target.format);
            }
        }
    }

    var result = {status: "failed", engine: "scientific-figure-design-jsx-1.0.0", output: null, object_count: 0, connector_count: 0, warnings: [], errors: []};
    var doc = null;
    try {
        if (typeof SFD_SPEC_PATH === "undefined" || typeof SFD_OUTPUT_PATH === "undefined") { throw new Error("SFD_SPEC_PATH and SFD_OUTPUT_PATH are required"); }
        var outputFile = new File(SFD_OUTPUT_PATH);
        if (outputFile.exists && !(typeof SFD_ALLOW_OVERWRITE !== "undefined" && SFD_ALLOW_OVERWRITE)) { throw new Error("Refusing to overwrite: " + SFD_OUTPUT_PATH); }
        var spec = parseJson(readText(SFD_SPEC_PATH));
        var specFile = new File(SFD_SPEC_PATH);
        var projectRoot = (typeof SFD_PROJECT_ROOT !== "undefined" && SFD_PROJECT_ROOT) ? SFD_PROJECT_ROOT : (specFile.parent.name === "models" ? specFile.parent.parent.fsName : specFile.parent.fsName);
        var factor = unitFactor(spec.document.units);
        var width = Number(spec.document.width) * factor;
        var height = Number(spec.document.height) * factor;
        var colorSpace = spec.document.color_mode === "CMYK" ? DocumentColorSpace.CMYK : DocumentColorSpace.RGB;
        doc = app.documents.add(colorSpace, width, height);
        doc.artboards[0].artboardRect = [0, height, width, 0];

        var layerMap = {};
        var i, model, layer, item;
        for (i = spec.layers.length - 1; i >= 0; i -= 1) {
            layer = doc.layers.add();
            layer.name = spec.layers[i].name;
            layer.visible = spec.layers[i].visible;
            layer.locked = false;
            layer.printable = spec.layers[i].printable;
            layerMap[spec.layers[i].id] = layer;
        }
        var assetMap = {};
        for (i = 0; i < spec.assets.length; i += 1) { assetMap[spec.assets[i].id] = spec.assets[i]; }
        var objectModels = {};
        for (i = 0; i < spec.objects.length; i += 1) {
            model = spec.objects[i];
            objectModels[model.id] = model;
            layer = findLayer(doc, layerMap, model.layer_id);
            item = makeObject(doc, spec, model, layer, factor, height, assetMap, projectRoot, result.warnings);
            if (item) { result.object_count += 1; }
        }
        var connectorLayer = layerMap["L-03"] || doc.layers.getByName("03_CONNECTORS");
        for (i = 0; i < spec.connectors.length; i += 1) {
            if (createConnector(spec.connectors[i], objectModels, connectorLayer, factor, height, spec, result.warnings)) { result.connector_count += 1; }
        }
        for (i = 0; i < spec.layers.length; i += 1) {
            if (layerMap[spec.layers[i].id]) { layerMap[spec.layers[i].id].locked = spec.layers[i].locked; }
        }
        var saveOptions = new IllustratorSaveOptions();
        saveOptions.pdfCompatible = true;
        doc.saveAs(outputFile, saveOptions);
        exportArtifacts(doc, spec.exports || [], projectRoot, result.warnings);
        result.status = "completed_unverified";
        result.output = SFD_OUTPUT_PATH;
    } catch (error) {
        result.errors.push(String(error));
        try { if (doc) { doc.close(SaveOptions.DONOTSAVECHANGES); } } catch (closeError) {}
    }
    var SFD_RESULT_JSON = stringify(result);
    SFD_RESULT_JSON;
}());
