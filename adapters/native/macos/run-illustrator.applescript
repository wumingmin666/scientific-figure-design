on replace_text(find_text, replacement_text, source_text)
    set AppleScript's text item delimiters to find_text
    set parts to text items of source_text
    set AppleScript's text item delimiters to replacement_text
    set source_text to parts as text
    set AppleScript's text item delimiters to ""
    return source_text
end replace_text

on jsx_quote(source_text)
    set source_text to my replace_text("\\", "\\\\", source_text)
    set source_text to my replace_text("\"", "\\\"", source_text)
    return source_text
end jsx_quote

on run argv
    if (count of argv) < 2 then error "usage: osascript run-illustrator.applescript SPEC_PATH OUTPUT_AI [ENGINE_PATH]"
    set specPath to item 1 of argv
    set outputPath to item 2 of argv
    if (count of argv) >= 3 then
        set enginePath to item 3 of argv
    else
        set scriptPath to POSIX path of (path to me)
        set scriptDirectory to do shell script "/usr/bin/dirname " & quoted form of scriptPath
        set engineDirectory to do shell script "cd " & quoted form of scriptDirectory & " && cd ../../engine && /bin/pwd"
        set enginePath to engineDirectory & "/main.jsx"
    end if
    set engineSource to read POSIX file enginePath as «class utf8»
    set projectRootSource to ""
    if (count of argv) >= 4 then set projectRootSource to "var SFD_PROJECT_ROOT=\"" & my jsx_quote(item 4 of argv) & "\";"
    set bootstrap to "var SFD_SPEC_PATH=\"" & my jsx_quote(specPath) & "\";var SFD_OUTPUT_PATH=\"" & my jsx_quote(outputPath) & "\";" & projectRootSource & "var SFD_ALLOW_OVERWRITE=false;" & engineSource
    tell application "Adobe Illustrator"
        activate
        set engineResult to do javascript bootstrap
    end tell
    return engineResult
end run
