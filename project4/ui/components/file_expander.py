"""
Generic file expander component for displaying and selecting files.

This component provides reusable file browsing functionality with selection,
clear buttons, and empty state handling.
"""

from typing import List, Optional
import streamlit as st


def file_expander(
    files: List[str],
    title: str,
    icon: str,
    session_key: str,
    button_key_prefix: str,
    empty_message: str,
    help_message: Optional[str] = None,
    expanded: bool = False
) -> None:
    """
    Create a file expander with selection functionality.
    
    Args:
        files: List of file names to display
        title: Title for the expander (e.g., "Requirements")
        icon: Icon to display with files (e.g., "📋")
        session_key: Session state key for selected file (e.g., "selected_req_file")
        button_key_prefix: Prefix for button keys (e.g., "req_btn")
        empty_message: Message to show when no files exist
        help_message: Optional help message when no files exist
        expanded: Whether expander should be expanded by default
    
    Returns:
        None - renders the expander directly
    """
    if files:
        with st.expander(f"{icon} {title} ({len(files)})", expanded=expanded):
            # Clear button
            clear_key = f"clear_{button_key_prefix}"
            if st.button(f"❌ Clear {title} Selection", key=clear_key):
                if session_key in st.session_state:
                    del st.session_state[session_key]
                st.rerun()
            
            # Current selection display
            current_selection = st.session_state.get(session_key)
            if current_selection:
                st.info(f"{icon} Selected: {current_selection}")
            
            st.write("**Click to select:**")
            # Individual buttons for each file
            for file in files:
                is_selected = st.session_state.get(session_key) == file
                button_type = "primary" if is_selected else "secondary"
                file_button_key = f"{button_key_prefix}_{file}"
                
                if st.button(f"{icon} {file}", key=file_button_key, type=button_type):
                    st.session_state[session_key] = file
                    st.rerun()
    else:
        st.info(f"*{empty_message}*")
        # Clear session state if no files exist
        if session_key in st.session_state:
            del st.session_state[session_key]
    
    # Display help message if provided and no files exist
    if not files and help_message:
        st.write(help_message)


def management_buttons(
    refresh_callback=None,
    clear_all_callback=None,
    refresh_help: str = "Refresh the file list",
    clear_all_help: str = "Delete all files"
) -> None:
    """
    Create standard management buttons (refresh and clear all).
    
    Args:
        refresh_callback: Function to call when refresh is clicked
        clear_all_callback: Function to call when clear all is clicked  
        refresh_help: Help text for refresh button
        clear_all_help: Help text for clear all button
    """
    st.markdown("---")
    
    # Refresh button
    if st.button("🔄 Refresh File List", help=refresh_help):
        if refresh_callback:
            refresh_callback()
        else:
            st.rerun()
    
    # Clear All Files button
    if st.button("🗑️ Clear All Files", type="secondary", help=clear_all_help):
        if clear_all_callback:
            success, message = clear_all_callback()
            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)
