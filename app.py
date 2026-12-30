from pathlib import Path
import math

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / 'demo_employees.csv'
FILTERS = [('Department', 'Departments'), ('Country', 'Countries'), ('BusinessUnit', 'Business units')]
PAYROLL = '#B04D91'
HEADCOUNT = '#74A7F0'
MEDIAN = '#F5BF63'
PLOT_BACKGROUND = '#182335'
PLOT_TEXT = '#EDF2F8'
GRID = '#33455B'

st.set_page_config(page_title='HR & Workforce Analytics Dashboard', layout='wide')

css_path = BASE_DIR / 'style.css'
if css_path.is_file():
    st.markdown(f'<style>{css_path.read_text(encoding="utf-8")}</style>', unsafe_allow_html=True)


@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    required = {'id', 'JobTitle', 'Department', 'Country', 'BusinessUnit', 'AnnualSalary'}
    if not required.issubset(df.columns):
        raise ValueError('The data is missing required columns.')
    df['AnnualSalary'] = pd.to_numeric(df['AnnualSalary'], errors='raise')
    if df[list(required)].isna().any().any() or not df['id'].is_unique:
        raise ValueError('The employee dataset contains missing values or duplicate IDs.')
    if not df['AnnualSalary'].map(math.isfinite).all() or (df['AnnualSalary'] < 0).any():
        raise ValueError('Annual salary values must be finite and nonnegative.')
    return df


def chart_style(fig, *, height=355, left=10, right=28, bottom=48):
    fig.update_layout(
        template='plotly_dark',
        paper_bgcolor=PLOT_BACKGROUND,
        plot_bgcolor=PLOT_BACKGROUND,
        font=dict(color=PLOT_TEXT, size=12),
        margin=dict(l=left, r=right, t=18, b=bottom),
        height=height,
        showlegend=False,
        hoverlabel=dict(bgcolor='#111827', font_color=PLOT_TEXT),
    )
    fig.update_xaxes(gridcolor=GRID, zerolinecolor=GRID, automargin=True)
    fig.update_yaxes(gridcolor=GRID, zerolinecolor=GRID, automargin=True)
    return fig


def render_chart(fig):
    st.plotly_chart(fig, use_container_width=True, theme=None, config={'displaylogo': False})


def payroll_figure(selection):
    summary = (
        selection.groupby('Department', as_index=False)
        .agg(Payroll=('AnnualSalary', 'sum'), Employees=('id', 'size'))
        .sort_values('Payroll', ascending=False)
    )
    fig = go.Figure(go.Bar(
        x=summary.Payroll,
        y=summary.Department,
        orientation='h',
        marker_color=PAYROLL,
        text=[f'{v / 1_000_000:.2f}M' if v >= 1_000_000 else f'{v:,.0f}' for v in summary.Payroll],
        textposition='outside',
        cliponaxis=False,
        customdata=summary[['Employees']].to_numpy(),
        hovertemplate='<b>%{y}</b><br>Total payroll: %{x:,.0f} units<br>Employees: %{customdata[0]:,}<extra></extra>',
    ))
    chart_style(fig, height=350, right=60)
    fig.update_yaxes(categoryorder='array', categoryarray=summary.Department.tolist(), autorange='reversed', showgrid=False)
    fig.update_xaxes(title_text='Total annual payroll (units)', range=[0, float(summary.Payroll.max()) * 1.24 or 1], tickformat='~s')
    return fig


def headcount_figure(selection):
    summary = selection.groupby('BusinessUnit', as_index=False).agg(Employees=('id', 'size')).sort_values('Employees', ascending=False)
    names = summary.BusinessUnit.replace({'Research & Development': 'R&D'})
    fig = go.Figure(go.Bar(
        x=summary.Employees,
        y=names,
        orientation='h',
        marker_color=HEADCOUNT,
        text=summary.Employees,
        textposition='outside',
        cliponaxis=False,
        customdata=summary[['BusinessUnit']].to_numpy(),
        hovertemplate='<b>%{customdata[0]}</b><br>Employees: %{x:,}<extra></extra>',
    ))
    chart_style(fig, height=350, right=45)
    fig.update_yaxes(categoryorder='array', categoryarray=names.tolist(), autorange='reversed', showgrid=False)
    fig.update_xaxes(title_text='Number of employees', range=[0, float(summary.Employees.max()) * 1.18], tickformat='d')
    return fig


def salary_bounds(all_data):
    # Fixed bins and axis range make the histogram comparable after filtering.
    width = 10_000
    lower = math.floor(all_data.AnnualSalary.min() / width) * width
    upper = (math.floor(all_data.AnnualSalary.max() / width) + 1) * width
    return lower, upper, width


def histogram_figure(selection, all_data):
    lower, upper, width = salary_bounds(all_data)
    fig = go.Figure(go.Histogram(
        x=selection.AnnualSalary,
        xbins=dict(start=lower, end=upper, size=width),
        marker=dict(color=PAYROLL, line=dict(color=PLOT_BACKGROUND, width=1)),
        hovertemplate='Salary bin: %{x}<br>Employees: %{y:,}<extra></extra>',
    ))
    chart_style(fig, height=355, bottom=52)
    fig.update_xaxes(title_text='Annual salary (units)', range=[lower, upper], tickformat='~s')
    fig.update_yaxes(title_text='Number of employees', rangemode='tozero', tickformat='d')
    fig.add_vline(x=float(selection.AnnualSalary.median()), line_dash='dash', line_color=MEDIAN, line_width=3)
    return fig


def box_figure(selection, all_data):
    lower, upper, _ = salary_bounds(all_data)
    order = selection.groupby('Department').AnnualSalary.median().sort_values(ascending=False).index.tolist()
    fig = px.box(
        selection, x='AnnualSalary', y='Department', orientation='h',
        category_orders={'Department': order}, points='outliers',
        color_discrete_sequence=[HEADCOUNT],
        labels={'AnnualSalary': 'Annual salary (units)', 'Department': 'Department'},
    )
    fig.update_traces(quartilemethod='linear', line=dict(color=HEADCOUNT, width=2), marker=dict(color=HEADCOUNT, size=5), fillcolor='rgba(116,167,240,0.24)')
    chart_style(fig, height=355, bottom=52)
    fig.update_yaxes(title_text=None, categoryorder='array', categoryarray=order, autorange='reversed', showgrid=False)
    fig.update_xaxes(range=[lower, upper], tickformat='~s')
    fig.add_vline(x=float(selection.AnnualSalary.median()), line_dash='dash', line_color=MEDIAN, line_width=2)
    return fig


def display_metrics(selection):
    salaries = selection.AnnualSalary
    cards = st.columns(4, gap='small')
    cards[0].metric('Employees', f'{len(selection):,}', help='Count of employees matching the active filters.')
    cards[1].metric('Total payroll', f'{salaries.sum():,.0f}', help='Sum of simulated annual salaries for the selected employees.')
    cards[2].metric('Mean salary', f'{salaries.mean():,.2f}', help='Sum of salaries divided by the selected employee count.')
    cards[3].metric('Median salary', f'{salaries.median():,.0f}', help='Middle salary of the selected employees; half are at or below it and half are at or above it.')


def summary_table(salaries):
    sd = salaries.std(ddof=1)
    return pd.DataFrame({
        'Statistic': ['Count', 'Mean', 'Median (50th percentile)', 'Standard deviation', 'Minimum', '25th percentile (Q1)', '75th percentile (Q3)', 'Maximum'],
        'Value': [f'{len(salaries):,}', f'{salaries.mean():,.2f}', f'{salaries.median():,.0f}',
                  f'{sd:,.2f}' if pd.notna(sd) else 'N/A (one record)',
                  f'{salaries.min():,.0f}', f'{salaries.quantile(.25):,.0f}',
                  f'{salaries.quantile(.75):,.0f}', f'{salaries.max():,.0f}'],
    })


try:
    df = load_data(DATA_PATH)
except (OSError, ValueError, pd.errors.ParserError):
    st.error('The employee dataset could not be loaded. Check demo_employees.csv and its columns.')
    st.stop()

filter_options = {column: sorted(df[column].unique().tolist()) for column, _ in FILTERS}


def reset_filters():
    for column, _ in FILTERS:
        st.session_state[f'filter_{column}'] = filter_options[column]


with st.sidebar:
    st.markdown('### Explore')
    selected = st.radio('View', ['Overview', 'Employee records'])
    st.markdown('### Filters')
    filters = {
        column: st.multiselect(label, filter_options[column], default=filter_options[column], key=f'filter_{column}')
        for column, label in FILTERS
    }
    st.button('Reset filters', on_click=reset_filters, use_container_width=True)
    st.caption('Filters apply to both views.')

mask = pd.Series(True, index=df.index)
for column, values in filters.items():
    mask &= df[column].isin(values)
selection = df.loc[mask]

st.title('HR & Workforce Analytics Dashboard')
st.caption(f'{len(selection):,} of {len(df):,} fictional employees selected. Annual salary amounts use illustrative units, not real employee data or currency-adjusted compensation.')

if selection.empty:
    st.info('No employees match your filters. Select at least one value in each category or reset the filters.')
    st.stop()

display_metrics(selection)

if selected == 'Overview':
    st.subheader('Workforce and payroll')
    left, right = st.columns(2, gap='medium')
    with left:
        st.markdown('**Total annual payroll by department**')
        render_chart(payroll_figure(selection))
        st.caption('Total payroll measures spending, not the typical individual salary.')
    with right:
        st.markdown('**Employee headcount by business unit**')
        render_chart(headcount_figure(selection))
        st.caption('Headcount provides context for differences in group payroll.')

    st.subheader('Salary distribution')
    left, right = st.columns([1, 1.15], gap='medium')
    median = selection.AnnualSalary.median()
    with left:
        st.markdown('**Distribution of individual annual salaries**')
        render_chart(histogram_figure(selection, df))
        st.caption(f'Each bar counts employees in a 10,000-unit salary interval. Amber dashed line: selected workforce median ({median:,.0f}).')
    with right:
        st.markdown('**Salary range and median by department**')
        render_chart(box_figure(selection, df))
        st.caption(f'Box: middle 50%; center line: department median; whiskers: spread; dots: potential outliers. Amber dashed line: selected workforce median ({median:,.0f}).')
else:
    st.subheader('Employee records')
    left, right = st.columns([2, 1], gap='medium')
    with left:
        default_columns = ['JobTitle', 'Department', 'BusinessUnit', 'AnnualSalary', 'Country']
        showdata = st.multiselect('Choose table columns', selection.columns.tolist(), default=default_columns)
        if showdata:
            st.dataframe(
                selection[showdata], use_container_width=True, hide_index=True, height=410,
                column_config={
                    'id': 'Employee ID',
                    'JobTitle': 'Job title',
                    'BusinessUnit': 'Business unit',
                    'AnnualSalary': st.column_config.NumberColumn('Annual salary', format='%.0f'),
                },
            )
        else:
            st.info('Select a column to display the table.')
    with right:
        st.markdown('**Salary statistics**')
        st.dataframe(summary_table(selection.AnnualSalary), use_container_width=True, hide_index=True, height=320)
        st.caption('Standard deviation is the sample standard deviation (n-1). All salary values are illustrative units.')
