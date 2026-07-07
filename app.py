import streamlit as st
import pandas as pd
import plotly.express as px

# 1. Настройка страницы
st.set_page_config(page_title="Аналитика аккредитации", layout="wide")

st.title("📊 Аналитический отчет по аккредитации")
st.markdown("Интерактивный дашборд для мониторинга аккредитованных организаций за полугодие.")

# 2. Загрузка данных
@st.cache_data
def load_data():
    # Замените 'data.csv' на ваш файл
    df = pd.read_csv('data.csv') 
    return df

df = load_data()

# 3. Боковая панель для фильтров
st.sidebar.header("Фильтры")
region = st.sidebar.multiselect("Выберите регион:", options=df['Регион'].unique(), default=df['Регион'].unique())
category = st.sidebar.multiselect("Выберите категорию:", options=df['Категория'].unique(), default=df['Категория'].unique())

# Применяем фильтры
df_filtered = df[(df['Регион'].isin(region)) & (df['Категория'].isin(category))]

# 4. Основная часть (KPI)
col1, col2, col3 = st.columns(3)
col1.metric("Всего организаций", len(df_filtered))
col2.metric("Уникальных регионов", df_filtered['Регион'].nunique())
col3.metric("Категорий деятельности", df_filtered['Категория'].nunique())

# 5. Визуализация
st.subheader("Распределение по регионам")
fig_region = px.bar(df_filtered.groupby('Регион').size().reset_index(name='Количество'), 
                    x='Регион', y='Количество', color='Регион', text_auto=True)
st.plotly_chart(fig_region, use_container_width=True)

st.subheader("Структура по категориям")
fig_cat = px.pie(df_filtered, names='Категория', hole=0.4)
st.plotly_chart(fig_cat, use_container_width=True)

# 6. Таблица данных
with st.expander("Посмотреть исходные данные"):
    st.dataframe(df_filtered)