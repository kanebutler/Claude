"""Streamlit web application for Google Maps Scraper."""

import streamlit as st
import asyncio
import pandas as pd
from datetime import datetime
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.scraper import GoogleMapsScraper, SearchFilters
from src.scraper.search import SearchQuery
from src.exporters import CSVExporter, ExcelExporter, JSONExporter
from config import settings, create_output_dir

# Page configuration
st.set_page_config(
    page_title="Google Maps Scraper",
    page_icon="🗺️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
    }
    .results-header {
        font-size: 1.5rem;
        font-weight: 600;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'search_results' not in st.session_state:
    st.session_state.search_results = []
if 'search_history' not in st.session_state:
    st.session_state.search_history = []


def display_header():
    """Display app header."""
    st.markdown('<div class="main-header">🗺️ Google Maps Scraper</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-header">Extract business data from Google Maps with ease</div>',
        unsafe_allow_html=True
    )
    st.markdown("---")


def display_sidebar():
    """Display sidebar with settings."""
    with st.sidebar:
        st.header("⚙️ Settings")

        st.subheader("Rate Limiting")
        delay = st.slider(
            "Delay between requests (seconds)",
            min_value=1.0,
            max_value=10.0,
            value=float(settings.DEFAULT_DELAY),
            step=0.5,
            help="Delay between consecutive requests to avoid rate limiting"
        )

        st.subheader("Advanced Options")
        use_proxy = st.checkbox("Use Proxy", value=False)
        proxy_url = None
        if use_proxy:
            proxy_url = st.text_input("Proxy URL", placeholder="http://proxy:port")

        verbose = st.checkbox("Verbose Logging", value=False)

        st.markdown("---")

        st.subheader("📚 About")
        st.info(
            "This tool extracts business information from Google Maps. "
            "Use responsibly and in compliance with Google's Terms of Service."
        )

        return {
            'delay': delay,
            'proxy_url': proxy_url if use_proxy else None,
            'verbose': verbose
        }


def display_search_form():
    """Display search form."""
    st.subheader("🔍 Search")

    col1, col2 = st.columns([2, 1])

    with col1:
        query = st.text_input(
            "Search Query",
            placeholder="e.g., restaurants, hotels, coffee shops",
            help="What type of business are you looking for?"
        )

    with col2:
        location = st.text_input(
            "Location",
            placeholder="e.g., New York, NY",
            help="Where to search (city, state, address, etc.)"
        )

    # Advanced filters
    with st.expander("🎯 Advanced Filters"):
        col1, col2, col3 = st.columns(3)

        with col1:
            limit = st.number_input(
                "Maximum Results",
                min_value=1,
                max_value=500,
                value=20,
                help="Maximum number of results to retrieve"
            )

        with col2:
            min_rating = st.number_input(
                "Minimum Rating",
                min_value=0.0,
                max_value=5.0,
                value=0.0,
                step=0.1,
                help="Filter by minimum rating (0-5 stars)"
            )

        with col3:
            min_reviews = st.number_input(
                "Minimum Reviews",
                min_value=0,
                value=0,
                help="Filter by minimum number of reviews"
            )

        col4, col5 = st.columns(2)

        with col4:
            has_website = st.checkbox("Must have website")

        with col5:
            has_phone = st.checkbox("Must have phone number")

    # Search button
    search_button = st.button("🔍 Search", type="primary", use_container_width=True)

    return {
        'query': query,
        'location': location,
        'limit': limit,
        'min_rating': min_rating if min_rating > 0 else None,
        'min_reviews': min_reviews if min_reviews > 0 else None,
        'has_website': has_website if has_website else None,
        'has_phone': has_phone if has_phone else None,
        'search_button': search_button
    }


async def perform_search(search_params, settings_params):
    """Perform the search operation."""
    search_query = SearchQuery(
        query=search_params['query'],
        location=search_params['location']
    )

    # Build filters
    filters = None
    if any([
        search_params['min_rating'],
        search_params['has_website'],
        search_params['has_phone'],
        search_params['min_reviews']
    ]):
        filters = SearchFilters(
            min_rating=search_params['min_rating'],
            has_website=search_params['has_website'],
            has_phone=search_params['has_phone'],
            min_reviews=search_params['min_reviews']
        )

    async with GoogleMapsScraper() as scraper:
        places = await scraper.search(
            search_query,
            limit=search_params['limit'],
            filters=filters
        )

    return places


def display_results(places):
    """Display search results."""
    if not places:
        st.warning("No results found. Try adjusting your search criteria.")
        return

    st.markdown(f'<div class="results-header">📊 Results ({len(places)} places found)</div>', unsafe_allow_html=True)

    # Convert to DataFrame
    data = []
    for place in places:
        data.append({
            'Name': place.name,
            'Category': place.category,
            'Rating': f"{place.rating:.1f}⭐" if place.rating else "N/A",
            'Reviews': place.reviews_count,
            'Phone': place.phone or "N/A",
            'Website': place.website or "N/A",
            'Address': place.address,
            'City': place.city or "N/A",
            'State': place.state or "N/A"
        })

    df = pd.DataFrame(data)

    # Display as interactive table
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Website": st.column_config.LinkColumn("Website"),
            "Rating": st.column_config.TextColumn("Rating"),
        }
    )

    # Export options
    st.markdown("### 💾 Export Results")
    col1, col2, col3 = st.columns(3)

    create_output_dir()

    with col1:
        if st.button("📄 Download CSV", use_container_width=True):
            csv_content = CSVExporter.export_to_string(places)
            st.download_button(
                label="💾 Save CSV",
                data=csv_content,
                file_name=f"google_maps_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )

    with col2:
        if st.button("📊 Download Excel", use_container_width=True):
            import io
            from openpyxl import Workbook

            # Create Excel file in memory
            output_path = f"./output/temp_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
            ExcelExporter.export(places, output_path)

            with open(output_path, 'rb') as f:
                excel_data = f.read()

            st.download_button(
                label="💾 Save Excel",
                data=excel_data,
                file_name=f"google_maps_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )

            # Clean up temp file
            Path(output_path).unlink(missing_ok=True)

    with col3:
        if st.button("📋 Download JSON", use_container_width=True):
            json_content = JSONExporter.export_to_string(places)
            st.download_button(
                label="💾 Save JSON",
                data=json_content,
                file_name=f"google_maps_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                mime="application/json",
                use_container_width=True
            )


def display_search_history():
    """Display search history."""
    if st.session_state.search_history:
        with st.expander("📜 Search History"):
            for i, entry in enumerate(reversed(st.session_state.search_history[-10:])):
                st.text(f"{i+1}. {entry['query']} in {entry['location']} - {entry['count']} results ({entry['timestamp']})")


def main():
    """Main application."""
    display_header()

    # Sidebar settings
    settings_params = display_sidebar()

    # Search form
    search_params = display_search_form()

    # Display search history
    display_search_history()

    # Handle search
    if search_params['search_button']:
        if not search_params['query']:
            st.error("Please enter a search query")
            return

        with st.spinner("🔍 Searching Google Maps..."):
            try:
                # Run async search
                places = asyncio.run(perform_search(search_params, settings_params))

                # Store results
                st.session_state.search_results = places

                # Add to history
                st.session_state.search_history.append({
                    'query': search_params['query'],
                    'location': search_params['location'] or "N/A",
                    'count': len(places),
                    'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                })

                st.success(f"✅ Found {len(places)} results!")

            except Exception as e:
                st.error(f"❌ Search failed: {str(e)}")
                return

    # Display results
    if st.session_state.search_results:
        display_results(st.session_state.search_results)


if __name__ == "__main__":
    main()
