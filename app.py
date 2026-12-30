from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / 'demo_employees.csv'

st.set_page_config(page_title='Business Analytics Dashboard', layout='wide')
st.subheader('Business Analytics Dashboard')
st.caption('Interactive portfolio demonstration using 1,000 synthetic employee records. All salaries and roles are fictional.')

css_path = BASE_DIR / 'style.css'
if css_path.is_file():
    st.markdown(f'<style>{css_path.read_text(encoding="utf-8")}</style>', unsafe_allow_html=True)

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    required = {'Department', 'Country', 'BusinessUnit', 'AnnualSalary', 'id'}
    if not required.issubset(df.columns):
        raise ValueError('The data is missing required columns.')
    df['AnnualSalary'] = pd.to_numeric(df['AnnualSalary'], errors='raise')
    return df

try:
    df = load_data(DATA_PATH)
except (OSError, ValueError, pd.errors.ParserError):
    st.error('The employee dataset could not be loaded. Check demo_employees.csv and its columns.')
    st.stop()

with st.sidebar:
    selected = st.radio('Main menu', ['Home', 'Table'])
    filters = {}
    for column, label in [('Department', 'Departments'), ('Country', 'Countries'), ('BusinessUnit', 'Business units')]:
        options = sorted(df[column].dropna().unique().tolist())
        filters[column] = st.multiselect(label, options, default=options)

mask = pd.Series(True, index=df.index)
for column, values in filters.items():
    mask &= df[column].isin(values)
selection = df.loc[mask]

if selection.empty:
    st.info('No employees match your filters. Select at least one value in each category.')
    st.stop()

if selected == 'Home':
    col1, col2, col3 = st.columns(3)
    col1.metric('Employees', f'{len(selection):,}')
    col2.metric('Total annual salary', f'{selection.AnnualSalary.sum():,.0f}')
    col3.metric('Maximum annual salary', f'{selection.AnnualSalary.max():,.0f}')

    colors = {'IT': '#146F9B', 'Engineering': '#00FFEE', 'Marketing': '#013CFE',
              'Sales': '#0190FF', 'Human Resources': '#EF01FF',
              'Finance': '#FF7001', 'Accounting': '#7001FF'}
    by_department = selection.groupby('Department', as_index=False)['AnnualSalary'].sum()
    by_unit = selection.groupby('BusinessUnit', as_index=False)['AnnualSalary'].sum()
    left, right = st.columns(2)
    with left:
        fig = px.pie(by_department, values='AnnualSalary', names='Department',
                     title='Salary by Department', color='Department', color_discrete_map=colors)
        fig.update_layout(legend_title='Department', paper_bgcolor='#171b2e')
        fig.update_traces(textinfo='percent', textposition='inside')
        st.plotly_chart(fig, use_container_width=True)
    with right:
        fig = px.bar(by_unit, x='BusinessUnit', y='AnnualSalary', text_auto='.2s',
                     title='Salary by Business Unit')
        fig.update_layout(paper_bgcolor='#171b2e')
        fig.update_traces(textposition='outside', cliponaxis=False)
        st.plotly_chart(fig, use_container_width=True)
else:
    # This dataset contains only generated fictional records.
    default_columns = [c for c in ['JobTitle', 'Department', 'BusinessUnit', 'AnnualSalary', 'Country'] if c in selection]
    showdata = st.multiselect('Choose table columns', selection.columns.tolist(), default=default_columns)
    if showdata:
        st.dataframe(selection[showdata], use_container_width=True)
    else:
        st.info('Select a column to display the table.')
    st.subheader('Numeric summary')
    st.dataframe(selection[['AnnualSalary']].describe().T, use_container_width=True)
