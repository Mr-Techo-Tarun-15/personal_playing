import button, format_diagnostics

while True:
    selected_diagnostic = format_diagnostics.show_diagnostics()
    button.execute_new_button(
        title="RETURN", 
        output_sequence=selected_diagnostic[1](),
        visuals=format_diagnostics.VISUAL_INDEX[selected_diagnostic[0]].visuals,
)