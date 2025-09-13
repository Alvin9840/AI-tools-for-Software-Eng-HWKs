"""
Three-column layout component for Streamlit pages.

This module provides a reusable three-column layout function that accepts
content functions for each column, promoting clean separation and reusability.
"""

from typing import Callable, List
import streamlit as st


def three_column_layout(
    left_content: Callable[[], None],
    center_content: Callable[[], None], 
    right_content: Callable[[], None],
    ratios: List[float] = [2, 1, 1],
    gap: str = "small"
) -> None:
    """
    Creates a 3-column layout with functional content rendering.
    
    This function creates a standardized three-column layout where each column's
    content is provided via callback functions. This promotes clean separation
    of concerns and makes the layout reusable across different pages.
    
    Args:
        left_content: Function that renders left column content
        center_content: Function that renders center column content  
        right_content: Function that renders right column content
        ratios: Column width ratios [left, center, right]. Defaults to [2, 1, 1]
        gap: Gap between columns ("small", "medium", "large"). Defaults to "small"
        
    Returns:
        None - renders the layout directly to the Streamlit page
        
    Example:
        ```python
        from ui.layouts.three_column import three_column_layout
        
        def render_main_content():
            st.write("Main content here")
            
        def render_sidebar():
            st.write("Sidebar content")
            
        def render_actions():
            st.button("Action")
            
        three_column_layout(
            left_content=render_main_content,
            center_content=render_sidebar,
            right_content=render_actions,
            ratios=[3, 1, 1]
        )
        ```
    """
    # Create the three columns with specified ratios and gap
    col1, col2, col3 = st.columns(ratios, gap=gap)
    
    # Render content in each column using the provided functions
    with col1:
        left_content()
    
    with col2:
        center_content()
    
    with col3:
        right_content()
