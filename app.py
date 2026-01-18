"""
Project Drishti: National Population Observability Portal
Government Command Center Dashboard - Professional Layout
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from fpdf import FPDF
import random
from datetime import datetime
import os
import sys
import subprocess

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Project DARPAN | Govt of India",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS (Government Portal Aesthetic)
# ==========================================
st.markdown("""
    <style>
    /* Global Styles */
    .main {
        background-color: #F9F9F9;
        font-family: 'Inter', 'Roboto', sans-serif;
    }
    
    /* Header/Navbar */
    .header-container {
        background: linear-gradient(135deg, #0056D2 0%, #003d99 100%);
        padding: 0;
        margin: -1rem -1rem 1.5rem -1rem;
        color: white;
        box-shadow: 0 2px 8px rgba(0,0,0,0.15);
        position: relative;
    }
    
    .header-content {
        display: flex;
        justify-content: center;
        align-items: center;
        flex-direction: column;
        padding: 1.5rem 2rem;
    }
    
    .header-title {
        font-size: 2rem;
        font-weight: 700;
        color: white;
        margin: 0;
        letter-spacing: 0.5px;
        text-align: center;
    }
    
    .header-subtitle {
        font-size: 0.875rem;
        color: rgba(255, 255, 255, 0.85);
        margin: 0.5rem 0 0 0;
        text-align: center;
        font-weight: 400;
        letter-spacing: 0.3px;
    }
    
    .header-right {
        position: absolute;
        right: 2rem;
        top: 50%;
        transform: translateY(-50%);
        display: flex;
        align-items: center;
        gap: 1.5rem;
        font-size: 0.85rem;
    }
    
    .status-dot {
        width: 10px;
        height: 10px;
        background-color: #5CB85C;
        border-radius: 50%;
        display: inline-block;
        margin-right: 5px;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    /* Modern Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    [data-testid="stSidebar"] > div:first-child {
        background: transparent !important;
    }
    
    /* Sidebar Header */
    .sidebar-header {
        padding: 1.5rem 1rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        background: rgba(15, 23, 42, 0.5);
        margin: -1rem -1rem 1rem -1rem;
    }
    
    .sidebar-logo {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        margin-bottom: 0.5rem;
    }
    
    .logo-icon {
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
    }
    
    .logo-text {
        display: flex;
        flex-direction: column;
    }
    
    .logo-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
        line-height: 1.2;
    }
    
    .logo-subtitle {
        font-size: 0.75rem;
        color: #94a3b8;
        margin: 0;
        line-height: 1.2;
    }
    
    /* Search Bar */
    .sidebar-search {
        margin: 1rem 0;
        position: relative;
    }
    
    .search-input {
        width: 100%;
        padding: 0.625rem 0.75rem 0.625rem 2.5rem;
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 8px;
        color: #ffffff;
        font-size: 0.875rem;
        transition: all 0.2s;
    }
    
    .search-input:focus {
        outline: none;
        border-color: #3b82f6;
        background: rgba(255, 255, 255, 0.08);
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
    }
    
    .search-icon {
        position: absolute;
        left: 0.75rem;
        top: 50%;
        transform: translateY(-50%);
        color: #64748b;
        font-size: 0.875rem;
    }
    
    /* Section Headers */
    .sidebar-section {
        margin: 1.5rem 0 0.75rem 0;
        padding: 0 1rem;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #64748b;
    }
    
    /* Navigation Items */
    .nav-item {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.75rem 1rem;
        margin: 0.25rem 0;
        border-radius: 8px;
        cursor: pointer;
        transition: all 0.2s;
        color: #cbd5e1;
        font-size: 0.875rem;
    }
    
    .nav-item:hover {
        background: rgba(255, 255, 255, 0.05);
        color: #ffffff;
    }
    
    .nav-item.active {
        background: rgba(59, 130, 246, 0.15);
        color: #60a5fa;
        border-left: 3px solid #3b82f6;
    }
    
    .nav-icon {
        width: 20px;
        height: 20px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.1rem;
    }
    
    /* Radio Buttons - Modern Style */
    [data-testid="stSidebar"] [data-baseweb="radio"] {
        background: transparent;
    }
    
    [data-testid="stSidebar"] label {
        color: #cbd5e1 !important;
        font-size: 0.875rem !important;
        padding: 0.5rem 0 !important;
    }
    
    [data-testid="stSidebar"] label:hover {
        color: #ffffff !important;
    }
    
    /* Ensure radio button text is visible */
    [data-testid="stSidebar"] [data-baseweb="radio"] label,
    [data-testid="stSidebar"] .stRadio > label {
        color: #cbd5e1 !important;
        font-size: 0.875rem !important;
        padding: 0.5rem 0 !important;
        display: flex !important;
        align-items: center !important;
        white-space: normal !important;
        overflow: visible !important;
        text-overflow: clip !important;
    }
    
    [data-testid="stSidebar"] [data-baseweb="radio"] label:hover,
    [data-testid="stSidebar"] .stRadio > label:hover {
        color: #ffffff !important;
    }
    
    /* Radio button option text */
    [data-testid="stSidebar"] .stRadio label > div:last-child {
        color: #cbd5e1 !important;
        font-size: 0.875rem !important;
        margin-left: 0.5rem !important;
    }
    
    /* Selectbox Styling */
    [data-testid="stSidebar"] [data-baseweb="select"] {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 8px;
        color: #ffffff;
    }
    
    [data-testid="stSidebar"] [data-baseweb="select"]:hover {
        background: rgba(255, 255, 255, 0.08);
        border-color: rgba(255, 255, 255, 0.2);
    }
    
    /* Professional Checkbox Styling - Inspired by shadcn Checkbox Design */
    [data-testid="stSidebar"] [data-baseweb="checkbox"] {
        width: 16px !important;
        height: 16px !important;
        min-width: 16px !important;
        min-height: 16px !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 4px !important;
        background: rgba(255, 255, 255, 0.05) !important;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05) !important;
        cursor: pointer !important;
        transition: all 0.2s ease !important;
        outline: none !important;
        position: relative !important;
        appearance: none !important;
        -webkit-appearance: none !important;
        -moz-appearance: none !important;
    }
    
    [data-testid="stSidebar"] [data-baseweb="checkbox"]:hover {
        border-color: rgba(59, 130, 246, 0.5) !important;
        background: rgba(255, 255, 255, 0.08) !important;
    }
    
    [data-testid="stSidebar"] [data-baseweb="checkbox"]:focus-visible {
        outline: 2px solid rgba(59, 130, 246, 0.7) !important;
        outline-offset: 2px !important;
    }
    
    /* Checked state - using :checked pseudo-class */
    [data-testid="stSidebar"] [data-baseweb="checkbox"]:checked {
        background: #3b82f6 !important;
        border-color: #3b82f6 !important;
    }
    
    /* Checkmark icon using ::after pseudo-element */
    [data-testid="stSidebar"] [data-baseweb="checkbox"]:checked::after {
        content: "" !important;
        position: absolute !important;
        top: 50% !important;
        left: 50% !important;
        transform: translate(-50%, -50%) !important;
        width: 9px !important;
        height: 9px !important;
        background-image: url("data:image/svg+xml,%3Csvg width='9' height='9' viewBox='0 0 9 9' fill='none' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath fill-rule='evenodd' clip-rule='evenodd' d='M8.53547 0.62293C8.88226 0.849446 8.97976 1.3142 8.75325 1.66099L4.5083 8.1599C4.38833 8.34356 4.19397 8.4655 3.9764 8.49358C3.75883 8.52167 3.53987 8.45309 3.3772 8.30591L0.616113 5.80777C0.308959 5.52987 0.285246 5.05559 0.563148 4.74844C0.84105 4.44128 1.31533 4.41757 1.62249 4.69547L3.73256 6.60459L7.49741 0.840706C7.72393 0.493916 8.18868 0.396414 8.53547 0.62293Z' fill='white'/%3E%3C/svg%3E") !important;
        background-repeat: no-repeat !important;
        background-position: center !important;
        background-size: contain !important;
        display: block !important;
    }
    
    /* Disabled state */
    [data-testid="stSidebar"] [data-baseweb="checkbox"]:disabled {
        opacity: 0.5 !important;
        cursor: not-allowed !important;
    }
    
    /* Checkbox container - ensure horizontal layout */
    [data-testid="stSidebar"] .stCheckbox {
        display: flex !important;
        align-items: center !important;
        flex-direction: row !important;
        width: 100% !important;
    }
    
    /* Hide ONLY the weird overlay span/box - keep the checkbox input visible */
    [data-testid="stSidebar"] label[data-baseweb="checkbox"] > span:first-child,
    [data-testid="stSidebar"] .stCheckbox label > span:first-child {
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        width: 0 !important;
        height: 0 !important;
        position: absolute !important;
        pointer-events: none !important;
    }
    
    /* Ensure the actual checkbox input is visible and properly styled */
    [data-testid="stSidebar"] label[data-baseweb="checkbox"] input[type="checkbox"],
    [data-testid="stSidebar"] .stCheckbox label input[type="checkbox"] {
        display: block !important;
        visibility: visible !important;
        opacity: 1 !important;
        width: 16px !important;
        height: 16px !important;
        position: relative !important;
        margin-right: 0.5rem !important;
        flex-shrink: 0 !important;
    }
    
    /* Checkbox label - main container */
    [data-testid="stSidebar"] label[data-baseweb="checkbox"],
    [data-testid="stSidebar"] .stCheckbox > label {
        display: flex !important;
        align-items: center !important;
        flex-direction: row !important;
        gap: 0.5rem !important;
        cursor: pointer !important;
        color: #cbd5e1 !important;
        font-size: 0.875rem !important;
        font-weight: 400 !important;
        padding: 0.5rem 0 !important;
        transition: color 0.2s ease !important;
        margin-bottom: 0.5rem !important;
        white-space: nowrap !important;
        writing-mode: horizontal-tb !important;
        width: 100% !important;
        position: relative !important;
    }
    
    [data-testid="stSidebar"] label[data-baseweb="checkbox"]:hover,
    [data-testid="stSidebar"] .stCheckbox > label:hover {
        color: #ffffff !important;
    }
    
    /* Fix ALL divs inside checkbox label to be horizontal */
    [data-testid="stSidebar"] label[data-baseweb="checkbox"] > div,
    [data-testid="stSidebar"] .stCheckbox label > div {
        display: flex !important;
        align-items: center !important;
        flex-direction: row !important;
        writing-mode: horizontal-tb !important;
        text-orientation: mixed !important;
        width: auto !important;
        min-width: 0 !important;
    }
    
    /* Fix the widget label container - this is where the text appears */
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"],
    [data-testid="stSidebar"] label[data-baseweb="checkbox"] [data-testid="stWidgetLabel"],
    [data-testid="stSidebar"] .stCheckbox [data-testid="stWidgetLabel"] {
        display: inline-flex !important;
        align-items: center !important;
        writing-mode: horizontal-tb !important;
        text-orientation: mixed !important;
        width: auto !important;
        height: auto !important;
        transform: none !important;
        visibility: visible !important;
        flex-direction: row !important;
    }
    
    /* Fix markdown container and text - CRITICAL for the actual text */
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
    [data-testid="stSidebar"] label[data-baseweb="checkbox"] [data-testid="stMarkdownContainer"],
    [data-testid="stSidebar"] .stCheckbox [data-testid="stMarkdownContainer"],
    [data-testid="stSidebar"] label[data-baseweb="checkbox"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] .stCheckbox [data-testid="stMarkdownContainer"] p {
        display: inline-block !important;
        writing-mode: horizontal-tb !important;
        text-orientation: mixed !important;
        white-space: normal !important;
        width: auto !important;
        height: auto !important;
        transform: none !important;
        line-height: normal !important;
        margin: 0 !important;
        padding: 0 !important;
        text-align: left !important;
    }
    
    /* Force ALL elements in checkbox to be horizontal - nuclear option */
    [data-testid="stSidebar"] .stCheckbox *,
    [data-testid="stSidebar"] label[data-baseweb="checkbox"] * {
        writing-mode: horizontal-tb !important;
        text-orientation: mixed !important;
    }
    
    /* Specifically target paragraph tags in checkbox */
    [data-testid="stSidebar"] label[data-baseweb="checkbox"] p,
    [data-testid="stSidebar"] .stCheckbox p {
        display: inline !important;
        writing-mode: horizontal-tb !important;
        text-orientation: mixed !important;
        white-space: normal !important;
        margin: 0 !important;
        padding: 0 !important;
        line-height: 1.5 !important;
    }
    
    /* Dividers */
    [data-testid="stSidebar"] hr {
        border-color: rgba(255, 255, 255, 0.1);
        margin: 1.5rem 0;
    }
    
    /* Profile Section */
    .sidebar-profile {
        margin-top: auto;
        padding: 1rem;
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        background: rgba(15, 23, 42, 0.5);
        margin-left: -1rem;
        margin-right: -1rem;
        margin-bottom: -1rem;
    }
    
    .profile-info {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.75rem;
        background: rgba(255, 255, 255, 0.05);
        border-radius: 8px;
        margin-bottom: 0.75rem;
    }
    
    .profile-avatar {
        width: 36px;
        height: 36px;
        background: linear-gradient(135deg, #64748b 0%, #475569 100%);
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #ffffff;
        font-weight: 600;
        font-size: 0.875rem;
    }
    
    .profile-details {
        flex: 1;
        min-width: 0;
    }
    
    .profile-name {
        font-size: 0.875rem;
        font-weight: 600;
        color: #ffffff;
        margin: 0;
        line-height: 1.2;
    }
    
    .profile-role {
        font-size: 0.75rem;
        color: #94a3b8;
        margin: 0;
        line-height: 1.2;
    }
    
    .profile-status {
        width: 8px;
        height: 8px;
        background: #10b981;
        border-radius: 50%;
        border: 2px solid #1e293b;
        margin-left: auto;
    }
    
    /* Badge Styling */
    .nav-badge {
        margin-left: auto;
        padding: 0.125rem 0.5rem;
        background: rgba(59, 130, 246, 0.2);
        color: #60a5fa;
        border-radius: 12px;
        font-size: 0.75rem;
        font-weight: 600;
    }
    
    /* All text in sidebar */
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] h4,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] div {
        color: #cbd5e1 !important;
    }
    
    [data-testid="stSidebar"] strong {
        color: #ffffff !important;
    }
    
    /* Professional Metric Cards - Inspired by Modern Card Design */
    .metric-card {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 16px;
        padding: 1.5rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1), 0 1px 2px rgba(0, 0, 0, 0.06);
        transition: all 0.2s ease;
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card:hover {
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1), 0 2px 4px rgba(0, 0, 0, 0.06);
        transform: translateY(-2px);
    }
    
    .metric-card-header {
        margin-bottom: 1rem;
    }
    
    .metric-card-label {
        font-size: 0.75rem;
        font-weight: 500;
        color: #6b7280;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.5rem;
        line-height: 1.2;
    }
    
    .metric-card-value {
        font-size: 2rem;
        font-weight: 600;
        color: #111827;
        font-family: 'Inter', 'Roboto', sans-serif;
        line-height: 1.2;
        margin: 0.5rem 0;
    }
    
    .metric-card-delta {
        font-size: 0.875rem;
        color: #6b7280;
        margin-top: 0.5rem;
        font-weight: 400;
    }
    
    .metric-card-delta.positive {
        display: inline-block;
        padding: 0.125rem 0.5rem;
        border-radius: 6px;
        background-color: #f0fdf4;
        color: #166534;
        border: 1px solid #bbf7d0;
        font-size: 0.75rem;
        font-weight: 500;
    }
    
    .metric-card-delta.negative {
        display: inline-block;
        padding: 0.125rem 0.5rem;
        border-radius: 6px;
        background-color: #fef2f2;
        color: #991b1b;
        border: 1px solid #fecaca;
        font-size: 0.75rem;
        font-weight: 500;
    }
    
    .metric-card-accent {
        position: absolute;
        top: 0;
        left: 0;
        width: 4px;
        height: 100%;
        background: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%);
    }
    
    /* Override Streamlit's default metric styling */
    .stMetric {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
    }
    
    .stMetric > div {
        background: transparent !important;
    }
    
    .stMetric label {
        display: none !important;
    }
    
    /* Buttons */
    .stButton>button {
        background-color: #0056D2;
        color: white;
        border-radius: 5px;
        border: none;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: background-color 0.3s;
    }
    
    .stButton>button:hover {
        background-color: #003d99;
    }
    
    /* Data Table */
    .dataframe {
        font-size: 0.9rem;
        border-radius: 8px;
        overflow: hidden;
    }
    
    /* Headers */
    h1 {
        color: #0e1117;
        font-family: 'Roboto Slab', 'Merriweather', serif;
        font-weight: 700;
    }
    
    h2, h3 {
        color: #0e1117;
        font-family: 'Roboto Slab', 'Merriweather', serif;
    }
    
    /* Section Dividers */
    .section-divider {
        border-top: 2px solid #e0e0e0;
        margin: 2rem 0;
    }
    
    /* Professional Alert Components - Inspired by shadcn Alert Design */
    .alert {
        display: flex;
        align-items: stretch;
        width: 100%;
        gap: 0.75rem;
        padding: 0.875rem;
        border-radius: 8px;
        font-size: 0.875rem;
        line-height: 1.5;
        margin: 0.5rem 0;
    }
    
    .alert-primary {
        background-color: #eff6ff;
        border: 1px solid #bfdbfe;
        color: #1e40af;
    }
    
    .alert-success {
        background-color: #f0fdf4;
        border: 1px solid #bbf7d0;
        color: #166534;
    }
    
    .alert-destructive {
        background-color: #fef2f2;
        border: 1px solid #fecaca;
        color: #991b1b;
    }
    
    .alert-warning {
        background-color: #fffbeb;
        border: 1px solid #fde68a;
        color: #92400e;
    }
    
    .alert-info {
        background-color: #f5f3ff;
        border: 1px solid #ddd6fe;
        color: #6b21a8;
    }
    
    .alert-secondary {
        background-color: #f9fafb;
        border: 1px solid #e5e7eb;
        color: #374151;
    }
    
    .alert-title {
        font-weight: 600;
        margin-bottom: 0.25rem;
    }
    
    .alert-description {
        font-size: 0.875rem;
        opacity: 0.9;
    }
    
    .alert-content {
        flex: 1;
        display: flex;
        flex-direction: column;
    }
    
    /* Badge/Status Indicators */
    .status-badge {
        display: inline-flex;
        align-items: center;
        padding: 0.25rem 0.625rem;
        border-radius: 6px;
        font-size: 0.75rem;
        font-weight: 500;
        line-height: 1;
    }
    
    .status-badge-success {
        background-color: #f0fdf4;
        color: #166534;
        border: 1px solid #bbf7d0;
    }
    
    .status-badge-destructive {
        background-color: #fef2f2;
        color: #991b1b;
        border: 1px solid #fecaca;
    }
    
    .status-badge-warning {
        background-color: #fffbeb;
        color: #92400e;
        border: 1px solid #fde68a;
    }
    
    .status-badge-info {
        background-color: #f5f3ff;
        color: #6b21a8;
        border: 1px solid #ddd6fe;
    }
    
    .status-badge-primary {
        background-color: #eff6ff;
        color: #1e40af;
        border: 1px solid #bfdbfe;
    }
    
    /* Override Streamlit's default alert styling */
    .stAlert {
        padding: 0 !important;
        margin: 0.5rem 0 !important;
    }
    
    .stAlert > div {
        padding: 0 !important;
        border-radius: 8px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# DATA LOADING (Cached)
# ==========================================
@st.cache_data
def load_data():
    """Load the dashboard master CSV, auto-generate if missing"""
    # Try multiple possible paths
    possible_paths = [
        "dashboard_master.csv",
        os.path.join(os.path.dirname(__file__), "dashboard_master.csv"),
        os.path.join(os.getcwd(), "dashboard_master.csv")
    ]
    
    csv_path = None
    for path in possible_paths:
        if os.path.exists(path):
            csv_path = path
            break
    
    # If CSV doesn't exist, try to auto-generate it
    if not csv_path:
        st.markdown("""
        <div class="alert alert-info">
            <div class="alert-content">
                <div class="alert-title">Generating Data File</div>
                <div class="alert-description">dashboard_master.csv not found. Attempting to generate it automatically...</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Try to run the data generation script
        try:
            import subprocess
            script_path = os.path.join(os.path.dirname(__file__), "create_dashboard_master.py")
            if os.path.exists(script_path):
                result = subprocess.run(
                    [sys.executable, script_path],
                    capture_output=True,
                    text=True,
                    timeout=300  # 5 minute timeout
                )
                if result.returncode == 0 and os.path.exists("dashboard_master.csv"):
                    csv_path = "dashboard_master.csv"
                    st.success("✅ Successfully generated dashboard_master.csv!")
                else:
                    st.warning(f"⚠️ Generation script output: {result.stdout[-500:]}")
            else:
                # If script doesn't exist, check if we have source data to generate from
                if os.path.exists("omni_analysis_results.csv") or os.path.exists("dashboard_ready_master.csv"):
                    st.info("💡 Source data files found. Please run create_dashboard_master.py manually or ensure dashboard_master.csv is in the repository.")
        except Exception as e:
            st.warning(f"⚠️ Could not auto-generate CSV: {str(e)}")
    
    if csv_path:
        try:
            df = pd.read_csv(csv_path)
            if 'pincode' in df.columns:
                df['pincode'] = df['pincode'].astype(str).str.split('.').str[0].str.strip()
            df = df.fillna({
                'state': 'Unknown',
                'district': 'Unknown',
                'Phantom_Index': 0,
                'Slum_Risk_Score': 0,
                'Labor_Intensity': 0,
                'Exclusion_Risk': 0,
                'Cluster_ID': 0,
                'lat': 0,
                'lon': 0
            })
            if 'Growth_Factor' not in df.columns:
                df['Growth_Factor'] = 0
            return df
        except Exception as e:
            st.error(f"❌ Error loading CSV: {str(e)}")
            return pd.DataFrame()
    else:
        st.markdown("""
        <div class="alert alert-destructive">
            <div class="alert-content">
                <div class="alert-title">Data File Missing</div>
                <div class="alert-description">
                    dashboard_master.csv not found and could not be auto-generated.<br><br>
                    <strong>Solution:</strong> Make sure dashboard_master.csv is included in your repository, or run create_dashboard_master.py locally and commit the file.
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.stop()

# Calculate Growth_Factor if not present
if 'Growth_Factor' not in df.columns:
    df['Growth_Factor'] = df.get('Exclusion_Risk', 0) / (df.get('Phantom_Index', 1) + 1)

# ==========================================
# GLOBAL HEADER (Navbar)
# ==========================================
st.markdown("""
    <div class="header-container">
        <div class="header-content">
            <h1 class="header-title">Project DARPAN</h1>
            <p class="header-subtitle">Digital Analytics and Research Platform for Advanced Network</p>
            <div class="header-right">
                <span><span class="status-dot"></span> SYSTEM ONLINE</span>
                <span>Last Updated: """ + datetime.now().strftime("%I:%M %p") + """</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# MODERN SIDEBAR DESIGN
# ==========================================
# Sidebar Header with Logo
st.sidebar.markdown("""
    <div class="sidebar-header">
        <div class="sidebar-logo">
            <div class="logo-icon">
                <span style="color: white; font-weight: bold; font-size: 1.2rem;">PD</span>
            </div>
            <div class="logo-text">
                <p class="logo-title">Project DARPAN</p>
                <p class="logo-subtitle">Command Center</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# Intelligence Layers Section
st.sidebar.markdown('<div class="sidebar-section">Intelligence Layers</div>', unsafe_allow_html=True)

# Intelligence Layer Selector
map_type = st.sidebar.radio(
    "",
    [
        "Ghost Map (Invisible Workforce)",
        "Slum Predictor (Urban Crisis)",
        "Worn Hand Index (Labor)",
        "Last Mile (Exclusion Risk)",
        "AI Policy Zones (Clustering)",
        "Generation Watch (Education Readiness)"
    ],
    key="intelligence_layer"
)

st.sidebar.markdown("---")

# Geographic Filters Section
st.sidebar.markdown('<div class="sidebar-section">Geographic Filters</div>', unsafe_allow_html=True)

selected_state = st.sidebar.selectbox(
    "Select State",
    ["All India"] + sorted([s for s in df['state'].unique() if pd.notna(s) and s != 'Unknown']),
    key="state_selector"
)

# District filter (disabled until state is chosen)
if selected_state != "All India":
    state_df = df[df['state'] == selected_state]
    districts = sorted([d for d in state_df['district'].unique() if pd.notna(d) and d != 'Unknown'])
    selected_district = st.sidebar.selectbox(
        "Select District",
        ["All Districts"] + districts,
        key="district_selector"
    )
else:
    selected_district = "All Districts"

st.sidebar.markdown("---")

# Map View Type Section
st.sidebar.markdown('<div class="sidebar-section">View Options</div>', unsafe_allow_html=True)

view_type = st.sidebar.radio(
    "",
    ["Density Heatmap", "Scatter Points"],
    key="view_type"
)

st.sidebar.markdown("---")

# Benchmark Selector
st.sidebar.markdown('<div class="sidebar-section">Benchmark</div>', unsafe_allow_html=True)

benchmark = st.sidebar.radio(
    "",
    ["Compare vs. National Avg", "Compare vs. State Avg"],
    key="benchmark"
)

st.sidebar.markdown("---")

# Advanced Tools Section
st.sidebar.markdown('<div class="sidebar-section">Advanced Tools</div>', unsafe_allow_html=True)

enable_twin_benchmarker = st.sidebar.checkbox("Twin Benchmarker", value=False, key="twin_benchmarker")


# ==========================================
# FILTER DATA BASED ON SELECTIONS
# ==========================================
plot_df = df.copy()

if selected_state != "All India":
    plot_df = plot_df[plot_df['state'] == selected_state]
    if selected_district != "All Districts":
        plot_df = plot_df[plot_df['district'] == selected_district]
        zoom_level = 10
        view_level = "District"
    else:
        zoom_level = 6
        view_level = "State"
else:
    zoom_level = 4
    view_level = "National"

# Remove rows without coordinates for mapping
map_df = plot_df[(plot_df['lat'].notna()) & (plot_df['lon'].notna()) & 
                 (plot_df['lat'] != 0) & (plot_df['lon'] != 0)].copy()

# ==========================================
# METRIC SELECTION BASED ON MAP TYPE
# ==========================================
metric_config = {
    "Ghost Map (Invisible Workforce)": {
        'col': 'Phantom_Index',
        'color_scale': 'Reds',
        'title': 'Ghost Zones: Invisible Workforce Detection',
        'kpi_label': 'Ghost Zones Detected',
        'threshold': 2.0
    },
    "Slum Predictor (Urban Crisis)": {
        'col': 'Slum_Risk_Score',
        'color_scale': 'Oranges',
        'title': 'Future Slum Risk Zones',
        'kpi_label': 'High Risk Zones',
        'threshold': 0.8
    },
    "Worn Hand Index (Labor)": {
        'col': 'Labor_Intensity',
        'color_scale': 'Viridis',
        'title': 'Labor Intensity: Manual Work Concentration',
        'kpi_label': 'High Labor Zones',
        'threshold': 1.5
    },
    "Last Mile (Exclusion Risk)": {
        'col': 'Exclusion_Risk',
        'color_scale': 'Inferno',
        'title': 'Last Mile Exclusion: Historically Underserved',
        'kpi_label': 'Exclusion Zones',
        'threshold': 20
    },
    "AI Policy Zones (Clustering)": {
        'col': 'Cluster_ID',
        'color_scale': 'Turbo',
        'title': 'AI-Driven Policy Zones',
        'kpi_label': 'Policy Zones',
        'threshold': 0,
        'categorical': True
    },
    "Generation Watch (Education Readiness)": {
        'col': 'Replacement_Rate',
        'color_scale': 'RdBu_r',  # Diverging: Red-White-Blue
        'title': 'Generation Watch: Education Infrastructure Readiness',
        'kpi_label': 'Crisis Zones',
        'threshold': 1.2,  # R > 1.2 = Crisis
        'has_classification': True,
        'classification_col': 'Education_Status'
    }
}

config = metric_config[map_type]
metric_col = config['col']

# ==========================================
# CALCULATE BENCHMARKS (Must be before aggregation)
# ==========================================
if benchmark == "Compare vs. National Avg":
    benchmark_value = df[metric_col].mean()
    benchmark_label = "National Avg"
else:
    if selected_state != "All India":
        benchmark_value = df[df['state'] == selected_state][metric_col].mean()
        benchmark_label = f"{selected_state} Avg"
    else:
        benchmark_value = df[metric_col].mean()
        benchmark_label = "National Avg"

# ==========================================
# AGGREGATE FOR NATIONAL VIEW (State-Level)
# ==========================================
if view_level == "National":
    # Aggregate by state for cleaner national view
    agg_dict = {
        metric_col: ['mean', 'max', 'count'],
        'lat': 'mean',
        'lon': 'mean'
    }
    
    # Add district column if it exists
    if 'district' in map_df.columns:
        agg_dict['district'] = 'nunique'
    
    state_agg = map_df.groupby('state').agg(agg_dict).reset_index()
    
    # Flatten multi-level column names
    # Method: Create new dataframe with properly named columns
    new_data = {'state': state_agg['state'].values}
    
    for col in state_agg.columns:
        if col == 'state':
            continue
        if isinstance(col, tuple):
            col_name = col[0]
            agg_type = col[1]
            
            # Keep lat and lon as original names
            if col_name == 'lat' and agg_type == 'mean':
                new_data['lat'] = state_agg[col].values
            elif col_name == 'lon' and agg_type == 'mean':
                new_data['lon'] = state_agg[col].values
            # Handle metric column aggregations
            elif col_name == metric_col:
                if agg_type == 'mean':
                    new_data[f'{metric_col}_mean'] = state_agg[col].values
                elif agg_type == 'max':
                    new_data[f'{metric_col}_max'] = state_agg[col].values
                elif agg_type == 'count':
                    new_data['pincode_count'] = state_agg[col].values
            # Handle district nunique
            elif col_name == 'district' and agg_type == 'nunique':
                new_data['district_count'] = state_agg[col].values
    
    # Create new dataframe with flat columns
    state_agg = pd.DataFrame(new_data)
    
    # Use mean for visualization, max for size
    if f'{metric_col}_mean' in state_agg.columns:
        state_agg[metric_col] = state_agg[f'{metric_col}_mean']
    else:
        state_agg[metric_col] = 0
    
    if f'{metric_col}_max' in state_agg.columns:
        state_agg['size_metric'] = state_agg[f'{metric_col}_max']
    else:
        state_agg['size_metric'] = state_agg[metric_col]
    
    # Calculate comparison metrics for aggregated data
    state_agg['vs_benchmark'] = state_agg[metric_col] - benchmark_value
    state_agg['vs_benchmark_pct'] = ((state_agg[metric_col] - benchmark_value) / (benchmark_value + 1)) * 100
    
    # Ensure district_count exists
    if 'district_count' not in state_agg.columns:
        state_agg['district_count'] = map_df.groupby('state')['district'].nunique().values if 'district' in map_df.columns else 0
    
    # Use aggregated data for national view
    map_df = state_agg.copy()
    aggregation_note = " (State-Level Aggregation)"
else:
    # Calculate comparison for non-national views
    map_df['vs_benchmark'] = map_df[metric_col] - benchmark_value
    map_df['vs_benchmark_pct'] = ((map_df[metric_col] - benchmark_value) / (benchmark_value + 1)) * 100
    aggregation_note = ""

# ==========================================
# MAIN DASHBOARD LAYOUT
# ==========================================
# Only show main dashboard if Twin Benchmarker is not enabled
if not enable_twin_benchmarker:
    # KPI CARDS (Professional Card Design)
    st.markdown("### Operational Status")
    kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

    # Card 1: Total Pincodes
    with kpi_col1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-card-accent"></div>
            <div class="metric-card-header">
                <div class="metric-card-label">Total Pincodes Scanned</div>
                <div class="metric-card-value">{len(plot_df):,}</div>
                <div class="metric-card-delta">{view_level} View</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # Card 2: Risk Zones / Clusters
    with kpi_col2:
        if config.get('categorical'):
            unique_clusters = plot_df[metric_col].nunique()
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-card-accent"></div>
                <div class="metric-card-header">
                    <div class="metric-card-label">{config['kpi_label']}</div>
                    <div class="metric-card-value">{unique_clusters}</div>
                    <div class="metric-card-delta">Policy Zones</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            risk_count = len(plot_df[plot_df[metric_col] > config['threshold']])
            risk_pct = risk_count/len(plot_df)*100 if len(plot_df) > 0 else 0
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-card-accent"></div>
                <div class="metric-card-header">
                    <div class="metric-card-label">{config['kpi_label']}</div>
                    <div class="metric-card-value">{risk_count:,}</div>
                    <div class="metric-card-delta">{risk_pct:.1f}% of total</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Card 3: Average Value
    with kpi_col3:
        if not config.get('categorical'):
            avg_value = plot_df[metric_col].mean()
            diff = avg_value - benchmark_value
            diff_pct = (diff / (benchmark_value + 1)) * 100
            delta_class = "positive" if diff < 0 else "negative"
            delta_sign = "+" if diff >= 0 else ""
            metric_name = metric_col.replace('_', ' ').title()
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-card-accent"></div>
                <div class="metric-card-header">
                    <div class="metric-card-label">Average {metric_name}</div>
                    <div class="metric-card-value">{avg_value:.3f}</div>
                    <div class="metric-card-delta {delta_class}">{delta_sign}{diff:.3f} vs {benchmark_label}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-card-accent"></div>
                <div class="metric-card-header">
                    <div class="metric-card-label">Total Zones</div>
                    <div class="metric-card-value">{len(plot_df):,}</div>
                    <div class="metric-card-delta">Active Zones</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Card 4: Peak / Classroom / View Level
    with kpi_col4:
        if map_type == "Generation Watch (Education Readiness)" and selected_district != "All Districts":
            district_data = plot_df[
                (plot_df['state'] == selected_state) & 
                (plot_df['district'] == selected_district)
            ]
            if not district_data.empty and 'Incoming_Students' in district_data.columns and 'Current_Capacity' in district_data.columns:
                total_incoming = district_data['Incoming_Students'].sum()
                total_current = district_data['Current_Capacity'].sum()
                projected_shortage = max(0, total_incoming - total_current)
                classroom_size = st.session_state.get('classroom_size', 40)
                classrooms_needed = int(np.ceil(projected_shortage / classroom_size)) if projected_shortage > 0 else 0
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-card-accent"></div>
                    <div class="metric-card-header">
                        <div class="metric-card-label">Classrooms Needed</div>
                        <div class="metric-card-value">{classrooms_needed}</div>
                        <div class="metric-card-delta">{projected_shortage:.0f} students</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-card-accent"></div>
                    <div class="metric-card-header">
                        <div class="metric-card-label">View Level</div>
                        <div class="metric-card-value">{view_level}</div>
                        <div class="metric-card-delta">Current Scope</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
        elif not config.get('categorical'):
            max_value = plot_df[metric_col].max()
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-card-accent"></div>
                <div class="metric-card-header">
                    <div class="metric-card-label">Peak Intensity</div>
                    <div class="metric-card-value">{max_value:.2f}</div>
                    <div class="metric-card-delta">Highest Risk Zone</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-card-accent"></div>
                <div class="metric-card-header">
                    <div class="metric-card-label">View Level</div>
                    <div class="metric-card-value">{view_level}</div>
                    <div class="metric-card-delta">Current Scope</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")

    # ==========================================
    # GEOSPATIAL INTERFACE (Hero Component)
    # ==========================================
    st.markdown(f"### Geospatial Intelligence View{aggregation_note}")
    if view_level == "National":
        st.markdown("""
        <div class="alert alert-info">
            <div class="alert-content">
                <div class="alert-title">National View</div>
                <div class="alert-description">Data aggregated by state for cleaner visualization. Select a state to drill down to district/pincode level.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    if not map_df.empty:
        # Calculate center
        if view_level == "National":
            center_lat = 22.5937
            center_lon = 78.9629
        else:
            center_lat = map_df['lat'].mean()
            center_lon = map_df['lon'].mean()
        
        # Create map based on view type
        if config.get('categorical'):
            # Adjust for national view
            if view_level == "National":
                hover_name_col = "state"
                hover_data_dict = {
                    "state": True,
                    metric_col: ':.0f',
                    "pincode_count": True if 'pincode_count' in map_df.columns else False
                }
                size_max = 30
                map_style = "carto-positron"
            else:
                hover_name_col = "district"
                hover_data_dict = {
                    "pincode": True,
                    "state": True,
                    "district": True,
                    metric_col: ':.0f'
                }
                size_max = 20
                map_style = "carto-darkmatter"
            
            fig = px.scatter_mapbox(
                map_df,
                lat="lat",
                lon="lon",
                color=metric_col,
                size=metric_col if view_level != "National" else 'size_metric' if 'size_metric' in map_df.columns else metric_col,
                color_discrete_sequence=px.colors.qualitative.Set3,
                size_max=size_max,
                zoom=zoom_level,
                center={"lat": center_lat, "lon": center_lon},
                mapbox_style=map_style,
                hover_name=hover_name_col,
                hover_data=hover_data_dict,
                height=600
            )
        elif view_type == "Density Heatmap":
            # Adjust radius and style based on view level
            if view_level == "National":
                # Larger radius for state-level aggregation
                radius = 50
                map_style = "carto-positron"  # Lighter style for national view
                hover_name_col = "state"
                hover_data_dict = {
                    "state": True,
                    metric_col: ':.3f',
                    "pincode_count": True,
                    "district_count": True
                }
            elif view_level == "State":
                radius = 25
                map_style = "carto-darkmatter"
                hover_name_col = "district"
                hover_data_dict = {
                    "pincode": True,
                    "state": True,
                    "district": True,
                    metric_col: ':.3f',
                    "vs_benchmark_pct": ':.1f'
                }
            else:  # District
                radius = 18
                map_style = "carto-darkmatter"
                hover_name_col = "district"
                hover_data_dict = {
                    "pincode": True,
                    "state": True,
                    "district": True,
                    metric_col: ':.3f',
                    "vs_benchmark_pct": ':.1f'
                }
                
                # Add Generation Watch specific hover data
                if map_type == "Generation Watch (Education Readiness)":
                    if 'Incoming_Students' in map_df.columns:
                        hover_data_dict["Incoming_Students"] = ':.0f'
                    if 'Current_Capacity' in map_df.columns:
                        hover_data_dict["Current_Capacity"] = ':.0f'
                    if 'Education_Status' in map_df.columns:
                        hover_data_dict["Education_Status"] = True
            
            fig = px.density_mapbox(
                map_df,
                lat="lat",
                lon="lon",
                z=metric_col,
                radius=radius,
                center={"lat": center_lat, "lon": center_lon},
                zoom=zoom_level,
                mapbox_style=map_style,
                color_continuous_scale=config['color_scale'],
                range_color=[map_df[metric_col].quantile(0.05), map_df[metric_col].quantile(0.95)],
                hover_name=hover_name_col,
                hover_data=hover_data_dict,
                height=600
            )
        else:
            # Scatter Points - Adjust based on view level
            if view_level == "National":
                # Use state-level size
                size_col = 'size_metric' if 'size_metric' in map_df.columns else metric_col
                size_max = 40
                map_style = "carto-positron"
                hover_name_col = "state"
                hover_data_dict = {
                    "state": True,
                    metric_col: ':.3f',
                    "pincode_count": True,
                    "district_count": True
                }
            else:
                size_col = metric_col
                size_max = 25
                map_style = "carto-positron"
                hover_name_col = "district"
                hover_data_dict = {
                    "pincode": True,
                    "state": True,
                    "district": True,
                    metric_col: ':.3f',
                    "vs_benchmark_pct": ':.1f'
                }
            
            fig = px.scatter_mapbox(
                map_df,
                lat="lat",
                lon="lon",
                color=metric_col,
                size=size_col,
                color_continuous_scale=config['color_scale'],
                size_max=size_max,
                zoom=zoom_level,
                center={"lat": center_lat, "lon": center_lon},
                mapbox_style=map_style,
                hover_name=hover_name_col,
                hover_data=hover_data_dict,
                height=600
            )
        
        fig.update_layout(
            margin={"r": 0, "t": 0, "l": 0, "b": 0}
        )
        
        st.plotly_chart(fig, width='stretch')
        
        # Benchmark info - Prominent display
        st.markdown("---")
        st.markdown("### Benchmark Analysis")
        info_cols = st.columns(3)
        
        with info_cols[0]:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-card-accent"></div>
                <div class="metric-card-header">
                    <div class="metric-card-label">{benchmark_label}</div>
                    <div class="metric-card-value">{benchmark_value:.3f}</div>
                    <div class="metric-card-delta">Reference Value</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            with info_cols[1]:
                current_avg = plot_df[metric_col].mean()
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-card-accent"></div>
                    <div class="metric-card-header">
                        <div class="metric-card-label">Current View Average</div>
                        <div class="metric-card-value">{current_avg:.3f}</div>
                        <div class="metric-card-delta">Selected Scope</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            with info_cols[2]:
                diff = current_avg - benchmark_value
                diff_pct = (diff / (benchmark_value + 1)) * 100
                delta_class = "positive" if diff < 0 else "negative"
                diff_icon = "↑" if diff > 0 else "↓"
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-card-accent"></div>
                    <div class="metric-card-header">
                        <div class="metric-card-label">Difference vs Benchmark</div>
                        <div class="metric-card-value">{diff_icon} {abs(diff):.3f}</div>
                        <div class="metric-card-delta {delta_class}">({diff_pct:+.1f}%)</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
    
    else:
        st.markdown("""
        <div class="alert alert-warning">
            <div class="alert-content">
                <div class="alert-title">No Data Available</div>
                <div class="alert-description">No geospatial data available for the selected filters.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# CALCULATE TOP RISKY (For PDF generation - always calculate)
# ==========================================
# Calculate top_risky for PDF generation, but only display when Twin Benchmarker is disabled
if not config.get('categorical'):
    top_risky = plot_df.nlargest(10, metric_col)[['pincode', 'district', 'state', metric_col]].copy()
    top_risky['vs_benchmark'] = top_risky[metric_col] - benchmark_value
    top_risky['vs_benchmark_pct'] = ((top_risky[metric_col] - benchmark_value) / (benchmark_value + 1)) * 100
    
    display_cols = ['pincode', 'district', 'state', metric_col, 'vs_benchmark_pct']
    top_risky_display = top_risky[display_cols].copy()
    top_risky_display.columns = ['Pincode', 'District', 'State', metric_col.replace('_', ' ').title(), f'% vs {benchmark_label}']
    top_risky_display[f'% vs {benchmark_label}'] = top_risky_display[f'% vs {benchmark_label}'].apply(lambda x: f"{x:+.1f}%")
else:
    top_risky = plot_df.groupby(['pincode', 'district', 'state', metric_col]).size().reset_index(name='count')
    top_risky = top_risky.sort_values('count', ascending=False).head(10)
    top_risky_display = top_risky[['pincode', 'district', 'state', 'count']].copy()
    top_risky_display.columns = ['Pincode', 'District', 'State', 'Count']

# ==========================================
# ACTION PANEL (The Kill List) - Only show when Twin Benchmarker is disabled
# ==========================================
if not enable_twin_benchmarker:
    st.markdown("---")
    st.markdown("### High Priority Zones (Action Required)")
    
    # Display the dataframe
    st.dataframe(
        top_risky_display,
        width='stretch',
        hide_index=True
    )

# ==========================================
# TWIN BENCHMARKER MODULE
# ==========================================
def render_twin_benchmarker(df):
    """Render the Twin Benchmarker comparative analysis module"""
    
    st.markdown("---")
    st.markdown("### Twin Benchmarker: Comparative Intelligence Engine")
    st.markdown("---")
    
    # Get available states and districts
    available_states = sorted([s for s in df['state'].unique() if pd.notna(s) and s != 'Unknown'])
    available_districts = df[df['district'].notna() & (df['district'] != 'Unknown')].groupby(['state', 'district']).size().reset_index()
    
    # 1. ENTITY SELECTORS (Split Screen)
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🔵 District A (Baseline)")
        state_a = st.selectbox(
            "State A",
            available_states,
            key='state_a',
            index=0 if len(available_states) > 0 else None
        )
        
        if state_a:
            districts_a = sorted([d for d in df[df['state'] == state_a]['district'].unique() 
                                 if pd.notna(d) and d != 'Unknown'])
            if districts_a:
                dist_a = st.selectbox(
                    "District A",
                    districts_a,
                    key='district_a',
                    index=0 if len(districts_a) > 0 else None
                )
            else:
                st.markdown("""
                <div class="alert alert-warning">
                    <div class="alert-content">
                        <div class="alert-title">No Districts Found</div>
                        <div class="alert-description">No districts available for selected state.</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                return
        else:
            return
    
    with col2:
        st.markdown("#### 🔴 District B (Challenger)")
        # Default to second state if available
        state_b_index = 1 if len(available_states) > 1 else 0
        state_b = st.selectbox(
            "State B",
            available_states,
            key='state_b',
            index=state_b_index
        )
        
        if state_b:
            districts_b = sorted([d for d in df[df['state'] == state_b]['district'].unique() 
                                 if pd.notna(d) and d != 'Unknown'])
            if districts_b:
                dist_b = st.selectbox(
                    "District B",
                    districts_b,
                    key='district_b',
                    index=0 if len(districts_b) > 0 else None
                )
            else:
                st.markdown("""
                <div class="alert alert-warning">
                    <div class="alert-content">
                        <div class="alert-title">No Districts Found</div>
                        <div class="alert-description">No districts available for selected state.</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                return
        else:
            return
    
    # Validation: Prevent same district comparison
    if state_a == state_b and dist_a == dist_b:
        st.markdown("""
        <div class="alert alert-destructive">
            <div class="alert-content">
                <div class="alert-title">Selection Required</div>
                <div class="alert-description">Please select two different districts for comparison.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # 2. DATA AGGREGATION (District-level averages)
    def aggregate_district_metrics(df, state, district):
        """Aggregate all pincodes in a district to get district-level metrics"""
        district_df = df[(df['state'] == state) & (df['district'] == district)]
        
        if district_df.empty:
            return None
        
        # Calculate averages for all metrics
        metrics = {
            'Phantom_Index': district_df['Phantom_Index'].mean() if 'Phantom_Index' in district_df.columns else 0,
            'Slum_Risk_Score': district_df['Slum_Risk_Score'].mean() if 'Slum_Risk_Score' in district_df.columns else 0,
            'Labor_Intensity': district_df['Labor_Intensity'].mean() if 'Labor_Intensity' in district_df.columns else 0,
            'Exclusion_Risk': district_df['Exclusion_Risk'].mean() if 'Exclusion_Risk' in district_df.columns else 0,
            'Replacement_Rate': district_df['Replacement_Rate'].mean() if 'Replacement_Rate' in district_df.columns else 0,
            'pincode_count': len(district_df),
            'state': state,
            'district': district
        }
        return metrics
    
    metric_a = aggregate_district_metrics(df, state_a, dist_a)
    metric_b = aggregate_district_metrics(df, state_b, dist_b)
    
    if metric_a is None or metric_b is None:
        st.markdown("""
        <div class="alert alert-destructive">
            <div class="alert-content">
                <div class="alert-title">Data Error</div>
                <div class="alert-description">Could not fetch data for one or both districts.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        return
    
    # 3. HEAD-TO-HEAD METRICS
    st.markdown("#### Head-to-Head Statistics")
    
    metrics_config = {
        "Ghost Index": "Phantom_Index",
        "Slum Risk": "Slum_Risk_Score",
        "Labor Intensity": "Labor_Intensity",
        "Exclusion Risk": "Exclusion_Risk"
    }
    
    # Add Growth Factor if available
    if metric_a.get('Growth_Factor', 0) > 0 or metric_b.get('Growth_Factor', 0) > 0:
        metrics_config["Growth Factor"] = "Growth_Factor"
    
    c_metrics = st.columns(len(metrics_config))
    
    for i, (label, col_name) in enumerate(metrics_config.items()):
        val_a = metric_a.get(col_name, 0)
        val_b = metric_b.get(col_name, 0)
        delta = val_a - val_b
        
        with c_metrics[i]:
            # Determine delta color: for risk metrics, lower is better (inverse)
            st.metric(
                label=label,
                value=f"{val_a:.3f}",
                delta=f"{delta:+.3f} vs {dist_b}",
                delta_color="inverse"  # Higher risk = red (bad)
            )
    
    st.markdown("---")
    
    # 4. RADAR CHART (Multi-Dimensional Risk Profile)
    st.markdown("#### Multi-Dimensional Risk Profile")
    
    # Prepare data for radar chart
    categories = list(metrics_config.keys())
    values_a = [metric_a.get(metrics_config[cat], 0) for cat in categories]
    values_b = [metric_b.get(metrics_config[cat], 0) for cat in categories]
    
    # Normalize to 0-1 scale using percentile-based approach
    # Get max values from full dataset for normalization
    max_values = {}
    for col_name in metrics_config.values():
        if col_name in df.columns:
            max_values[col_name] = df[col_name].quantile(0.95)  # Use 95th percentile
        else:
            max_values[col_name] = max(max(values_a), max(values_b)) if values_a or values_b else 1
    
    # Normalize values
    normalized_a = [min(1.0, v / (max_values[metrics_config[cat]] + 0.01)) for v, cat in zip(values_a, categories)]
    normalized_b = [min(1.0, v / (max_values[metrics_config[cat]] + 0.01)) for v, cat in zip(values_b, categories)]
    
    # Create radar chart
    fig_radar = go.Figure()
    
    # District A (Blue)
    fig_radar.add_trace(go.Scatterpolar(
        r=normalized_a,
        theta=categories,
        fill='toself',
        name=f"{dist_a} (A)",
        line_color='#0056D2',
        fillcolor='rgba(0, 86, 210, 0.3)'
    ))
    
    # District B (Red)
    fig_radar.add_trace(go.Scatterpolar(
        r=normalized_b,
        theta=categories,
        fill='toself',
        name=f"{dist_b} (B)",
        line_color='#D9534F',
        fillcolor='rgba(217, 83, 79, 0.3)'
    ))
    
    fig_radar.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 1.1]
            )
        ),
        showlegend=True,
        height=500,
        title="Comparative Risk Topology",
        font=dict(size=12)
    )
    
    st.plotly_chart(fig_radar, width='stretch')
    
    st.markdown("---")
    
    # 5. GROUPED BAR CHART (Detailed Comparison)
    st.markdown("#### Detailed Metrics Comparison")
    
    # Prepare data for bar chart
    bar_data = {
        'Metric': categories,
        f'{dist_a}': values_a,
        f'{dist_b}': values_b
    }
    
    bar_df = pd.DataFrame(bar_data)
    
    fig_bar = go.Figure()
    
    # District A bars (Blue)
    fig_bar.add_trace(go.Bar(
        name=f'{dist_a} (A)',
        x=bar_df['Metric'],
        y=bar_df[f'{dist_a}'],
        marker_color='#0056D2',
        text=[f'{v:.3f}' for v in values_a],
        textposition='outside'
    ))
    
    # District B bars (Red)
    fig_bar.add_trace(go.Bar(
        name=f'{dist_b} (B)',
        x=bar_df['Metric'],
        y=bar_df[f'{dist_b}'],
        marker_color='#D9534F',
        text=[f'{v:.3f}' for v in values_b],
        textposition='outside'
    ))
    
    fig_bar.update_layout(
        barmode='group',
        height=400,
        xaxis_title="Metric",
        yaxis_title="Value",
        showlegend=True,
        font=dict(size=11)
    )
    
    st.plotly_chart(fig_bar, width='stretch')
    
    st.markdown("---")
    
    # 6. AUTOMATED INSIGHT GENERATOR
    st.markdown("#### Automated Intelligence Summary")
    
    # Context information
    st.markdown(f"""
    <div style="margin: 1rem 0; padding: 0.75rem; color: #374151; font-size: 0.875rem;">
        <strong>Context:</strong><br>
        • {dist_a} ({state_a}): {metric_a.get('pincode_count', 0)} pincodes analyzed<br>
        • {dist_b} ({state_b}): {metric_b.get('pincode_count', 0)} pincodes analyzed
    </div>
    """, unsafe_allow_html=True)
    
    # Calculate percentage differences
    insights = []
    largest_gap_metric = None
    largest_gap_pct = 0
    
    for label, col_name in metrics_config.items():
        val_a = metric_a.get(col_name, 0)
        val_b = metric_b.get(col_name, 0)
        
        if val_b > 0:
            pct_diff = ((val_a - val_b) / val_b) * 100
        else:
            pct_diff = 0 if val_a == 0 else 100
        
        if abs(pct_diff) > abs(largest_gap_pct):
            largest_gap_pct = pct_diff
            largest_gap_metric = (label, col_name, val_a, val_b)
    
    # Generate insight text
    if largest_gap_metric:
        label, col_name, val_a, val_b = largest_gap_metric
        
        # Determine which district is worse
        if col_name in ['Phantom_Index', 'Slum_Risk_Score', 'Labor_Intensity', 'Exclusion_Risk']:
            # Higher is worse for risk metrics
            worse_district = dist_a if val_a > val_b else dist_b
            better_district = dist_b if val_a > val_b else dist_a
            worse_val = val_a if val_a > val_b else val_b
            better_val = val_b if val_a > val_b else val_a
        elif col_name == 'Replacement_Rate':
            # For Replacement_Rate, higher is worse (crisis)
            worse_district = dist_a if val_a > val_b else dist_b
            better_district = dist_b if val_a > val_b else dist_a
            worse_val = val_a if val_a > val_b else val_b
            better_val = val_b if val_a > val_b else val_a
        else:
            # For other metrics, context matters
            worse_district = dist_a if val_a < val_b else dist_b
            better_district = dist_b if val_a < val_b else dist_a
            worse_val = val_a if val_a < val_b else val_b
            better_val = val_b if val_a < val_b else val_a
        
        insight_text = f"""
        <strong>Key Finding:</strong> {dist_a} shows <strong>{largest_gap_pct:+.1f}%</strong> difference in {label} compared to {dist_b} 
        ({val_a:.3f} vs {val_b:.3f}). This represents the most significant gap between the two districts.
        """
        
        # Add metric-specific insights
        if col_name == 'Phantom_Index':
            insight_text += f"<br><br><strong>Analysis:</strong> {worse_district} has a <strong>{((worse_val / (better_val + 0.01)) - 1) * 100:.0f}% higher</strong> Invisible Workforce density, indicating severe undocumented labor concentration."
            recommendation = f"<strong>Recommendation:</strong> Deploy Mobile Aadhaar Units to {worse_district} for workforce identification and formalization."
        elif col_name == 'Replacement_Rate':
            insight_text += f"<br><br><strong>Analysis:</strong> {worse_district} has a <strong>{((worse_val / (better_val + 0.01)) - 1) * 100:.0f}% higher</strong> Replacement Rate, indicating {worse_district} will face greater education infrastructure pressure."
            if worse_val > 1.2:
                recommendation = f"<strong>Recommendation:</strong> Build new schools in {worse_district} immediately. Incoming students exceed current capacity by {((worse_val - 1) * 100):.1f}%."
            elif worse_val < 0.8:
                recommendation = f"<strong>Recommendation:</strong> Consider school consolidation in {worse_district}. Current capacity exceeds incoming students."
            else:
                recommendation = f"<strong>Recommendation:</strong> Maintain current infrastructure in {worse_district}. Student population is balanced."
        elif col_name == 'Slum_Risk_Score':
            insight_text += f"<br><br><strong>Analysis:</strong> {worse_district} shows significantly higher Slum Formation risk, suggesting imminent urban crisis formation."
            recommendation = f"<strong>Recommendation:</strong> Allocate Housing Budget and Infrastructure Development to {worse_district} to prevent slum formation."
        elif col_name == 'Labor_Intensity':
            insight_text += f"<br><br><strong>Analysis:</strong> {worse_district} has higher manual labor concentration, requiring mobile enrollment units for accessibility."
            recommendation = f"<strong>Recommendation:</strong> Deploy Mobile Aadhaar Units to {worse_district} to reach labor-intensive populations."
        elif col_name == 'Exclusion_Risk':
            insight_text += f"<br><br><strong>Analysis:</strong> {worse_district} shows higher exclusion risk with {worse_val:.0f} late adult enrolments, indicating historically excluded populations."
            recommendation = f"<strong>Recommendation:</strong> Conduct targeted outreach programs in {worse_district} to identify and enroll excluded populations."
        else:
            recommendation = f"<strong>Recommendation:</strong> Review policy interventions for {worse_district} based on comparative analysis."
        
        st.markdown(f"""
        <div class="alert alert-info">
            <div class="alert-content">
                <div class="alert-title">Intelligence Summary</div>
                <div class="alert-description">{insight_text}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="alert alert-success">
            <div class="alert-content">
                <div class="alert-title">Recommendation</div>
                <div class="alert-description">{recommendation}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Additional context
    st.markdown(f"""
    <div style="margin: 1rem 0; padding: 0.75rem; color: #374151; font-size: 0.875rem; line-height: 1.6;">
        <strong>Context:</strong><br>
        • {dist_a} ({state_a}): {metric_a['pincode_count']} pincodes analyzed<br>
        • {dist_b} ({state_b}): {metric_b['pincode_count']} pincodes analyzed
    </div>
    """, unsafe_allow_html=True)

# Render Twin Benchmarker if enabled (full page mode)
if enable_twin_benchmarker:
    render_twin_benchmarker(df)

# ==========================================
# PDF GENERATION FUNCTION (Defined before use)
# ==========================================
def generate_deployment_order(pincode, district, state, map_type, metric_value, config):
    """Generate government-style deployment order PDF"""
    
    order_suffix = ''.join(random.choices('ABCDEFGHJKLMNPQRSTUVWXYZ0123456789', k=4))
    order_number = f"UIDAI-2026-{order_suffix}"
    
    pdf = FPDF()
    pdf.add_page()
    
    # Header
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'UNIQUE IDENTIFICATION AUTHORITY OF INDIA (UIDAI)', 0, 1, 'C')
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 5, 'Government of India', 0, 1, 'C')
    pdf.ln(10)
    
    # Order details
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, f'ORDER NO: {order_number}', 0, 1, 'L')
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 5, f'Date: {datetime.now().strftime("%d-%m-%Y")}', 0, 1, 'L')
    pdf.ln(5)
    
    # Recipient
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, f'TO: District Magistrate, {district}', 0, 1, 'L')
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 5, f'State: {state}', 0, 1, 'L')
    pdf.ln(5)
    
    # Subject
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, f'SUBJECT: Immediate Deployment of Mobile Aadhaar Units to Pincode {pincode}', 0, 1, 'L')
    pdf.ln(5)
    
    # Reason section
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 8, 'REASON:', 0, 1, 'L')
    pdf.set_font('Arial', '', 10)
    
    if map_type == "Ghost Map (Invisible Workforce)":
        percentage = (metric_value - 1) * 100 if metric_value > 1 else 0
        reason_text = f"Biometric Activity exceeds Census Baseline by {percentage:.0f}%. High risk of invisible workforce detected. Phantom Index: {metric_value:.2f}."
    elif map_type == "Slum Predictor (Urban Crisis)":
        reason_text = f"Future Slum Risk Score: {metric_value:.3f}. High migration pressure + infrastructure collapse detected. Immediate intervention required to prevent slum formation."
    elif map_type == "Worn Hand Index (Labor)":
        reason_text = f"Labor Intensity Ratio: {metric_value:.2f}. High manual labor concentration requiring mobile enrollment units. Significant workforce mobility detected."
    elif map_type == "Last Mile (Exclusion Risk)":
        reason_text = f"Exclusion Risk: {metric_value:.0f} late adult enrolments detected. Historically excluded population identified. Critical need for outreach."
    elif map_type == "Generation Watch (Education Readiness)":
        # Get education status if available
        pincode_data = df[(df['pincode'] == pincode)]
        education_status = pincode_data['Education_Status'].iloc[0] if not pincode_data.empty and 'Education_Status' in pincode_data.columns else "Unknown"
        incoming = pincode_data['Incoming_Students'].iloc[0] if not pincode_data.empty and 'Incoming_Students' in pincode_data.columns else 0
        current = pincode_data['Current_Capacity'].iloc[0] if not pincode_data.empty and 'Current_Capacity' in pincode_data.columns else 0
        
        if metric_value > 1.2:
            shortage = incoming - current
            classrooms_needed = int(np.ceil(shortage / 40)) if shortage > 0 else 0
            reason_text = f"Replacement Rate: {metric_value:.3f}. Status: {education_status}. Incoming students ({incoming:.0f}) exceed current capacity ({current:.0f}) by {((metric_value - 1) * 100):.1f}%. Immediate infrastructure expansion required. Estimated {classrooms_needed} new classrooms needed."
        elif metric_value < 0.8:
            reason_text = f"Replacement Rate: {metric_value:.3f}. Status: {education_status}. Current capacity ({current:.0f}) exceeds incoming students ({incoming:.0f}). Consider school consolidation and conversion of classrooms to vocational labs."
        else:
            reason_text = f"Replacement Rate: {metric_value:.3f}. Status: {education_status}. Balanced student population. Maintain current infrastructure capacity."
    else:
        cluster_names = {0: "Stable Rural Zone", 1: "Industrial Hub", 2: "Migration Transit", 3: "High Exclusion Zone"}
        cluster_name = cluster_names.get(int(metric_value), f"Policy Zone {int(metric_value)}")
        reason_text = f"Policy Zone Type: {cluster_name}. Strategic intervention required based on AI clustering analysis."
    
    pdf.multi_cell(0, 6, reason_text)
    pdf.ln(5)
    
    # Metrics table
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 8, 'LOCATION DETAILS:', 0, 1, 'L')
    pdf.set_font('Arial', '', 10)
    
    details = [
        ['Pincode', str(pincode)],
        ['District', district],
        ['State', state],
        ['Metric Value', f"{metric_value:.3f}"],
    ]
    
    col_width = 90
    row_height = 7
    for detail in details:
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(col_width, row_height, detail[0] + ':', 0, 0, 'L')
        pdf.set_font('Arial', '', 10)
        pdf.cell(col_width, row_height, detail[1], 0, 1, 'L')
    
    pdf.ln(5)
    
    # Action items
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 8, 'ACTION REQUIRED:', 0, 1, 'L')
    pdf.set_font('Arial', '', 10)
    pdf.multi_cell(0, 6, "1. Deploy mobile Aadhaar enrollment unit to the specified pincode within 7 days.\n2. Conduct outreach program to identify and enroll excluded populations.\n3. Submit deployment report within 14 days of completion.")
    
    pdf.ln(5)
    
    # Footer
    pdf.set_font('Arial', 'I', 9)
    pdf.cell(0, 5, 'This is an automated deployment order generated by Project Drishti Observability Portal.', 0, 1, 'C')
    
    return pdf, order_number

# ==========================================
# PDF GENERATION UI - Always visible
# ==========================================
st.markdown("---")
st.markdown("### Generate Deployment Order")

gen_col1, gen_col2 = st.columns([3, 1])

with gen_col1:
    if not top_risky.empty and 'pincode' in top_risky.columns:
        pincode_options = top_risky['pincode'].unique().tolist()
        selected_pincode = st.selectbox(
            "Select Pincode for Deployment Order:",
            options=pincode_options,
            format_func=lambda x: f"{x} - {top_risky[top_risky['pincode']==x]['district'].iloc[0]}, {top_risky[top_risky['pincode']==x]['state'].iloc[0]}",
            key="pincode_selector"
        )
    else:
        if not plot_df.empty:
            pincode_options = sorted(plot_df['pincode'].unique().tolist())[:100]
            selected_pincode = st.selectbox("Select Pincode:", options=pincode_options, key="pincode_selector")
        else:
            selected_pincode = st.text_input("Enter Pincode:", value="", key="pincode_input")

with gen_col2:
    generate_pdf = st.button("Generate Order", type="primary", use_container_width=False)

if generate_pdf and selected_pincode:
    pincode_data = plot_df[plot_df['pincode'] == str(selected_pincode)]
    
    if not pincode_data.empty:
        row = pincode_data.iloc[0]
        metric_value = row[metric_col]
        
        pdf, order_num = generate_deployment_order(
            pincode=str(selected_pincode),
            district=str(row['district']),
            state=str(row['state']),
            map_type=map_type,
            metric_value=metric_value,
            config=config
        )
        
        pdf_filename = f"deployment_order_{selected_pincode}_{order_num}.pdf"
        pdf.output(pdf_filename)
        
        with open(pdf_filename, "rb") as pdf_file:
            st.download_button(
                label="Download Deployment Order",
                data=pdf_file,
                file_name=pdf_filename,
                mime="application/pdf",
                width='stretch'
            )
        
        st.markdown(f"""
        <div class="alert alert-success">
            <div class="alert-content">
                <div class="alert-title">Order Generated</div>
                <div class="alert-description">Deployment Order {order_num} generated successfully!</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="alert alert-destructive">
            <div class="alert-content">
                <div class="alert-title">Pincode Not Found</div>
                <div class="alert-description">Pincode {selected_pincode} not found in current view.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# FOOTER
# ==========================================
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666; font-size: 12px; padding: 1rem;'>"
    "Project Drishti: National Population Observability Portal | "
    "Unique Identification Authority of India (UIDAI) | "
    f"Data as of {datetime.now().strftime('%d %B %Y')} | "
    "Government of India"
    "</div>",
    unsafe_allow_html=True
)
