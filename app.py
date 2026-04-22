{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "23dabef8-85cd-40dd-b03e-e823e74c4c08",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-04-22 17:17:33.968 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:33.969 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.138 \n",
      "  \u001b[33m\u001b[1mWarning:\u001b[0m to view this Streamlit app on a browser, run it with the following\n",
      "  command:\n",
      "\n",
      "    streamlit run /Users/khy/Desktop/anaconda3/lib/python3.13/site-packages/ipykernel_launcher.py [ARGUMENTS]\n",
      "2026-04-22 17:17:34.139 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.140 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.140 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.141 No runtime found, using MemoryCacheStorageManager\n",
      "2026-04-22 17:17:34.143 No runtime found, using MemoryCacheStorageManager\n",
      "2026-04-22 17:17:34.144 No runtime found, using MemoryCacheStorageManager\n",
      "2026-04-22 17:17:34.145 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.146 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.147 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.163 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.164 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.165 No runtime found, using MemoryCacheStorageManager\n",
      "2026-04-22 17:17:34.166 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.167 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.168 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.178 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.178 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.184 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.185 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.185 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.186 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.187 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.188 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.189 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.190 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.191 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-04-22 17:17:34.193 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    },
    {
     "ename": "ValueError",
     "evalue": "cannot convert float NaN to integer",
     "output_type": "error",
     "traceback": [
      "\u001b[0;31m---------------------------------------------------------------------------\u001b[0m",
      "\u001b[0;31mValueError\u001b[0m                                Traceback (most recent call last)",
      "Cell \u001b[0;32mIn[1], line 55\u001b[0m\n\u001b[1;32m     48\u001b[0m selected_companies \u001b[38;5;241m=\u001b[39m st\u001b[38;5;241m.\u001b[39msidebar\u001b[38;5;241m.\u001b[39mmultiselect(\n\u001b[1;32m     49\u001b[0m     \u001b[38;5;124m\"\u001b[39m\u001b[38;5;124m选择白酒企业\u001b[39m\u001b[38;5;124m\"\u001b[39m,\n\u001b[1;32m     50\u001b[0m     options\u001b[38;5;241m=\u001b[39mcompanies,\n\u001b[1;32m     51\u001b[0m     default\u001b[38;5;241m=\u001b[39mcompanies[:\u001b[38;5;241m4\u001b[39m] \u001b[38;5;28;01mif\u001b[39;00m \u001b[38;5;28mlen\u001b[39m(companies) \u001b[38;5;241m>\u001b[39m\u001b[38;5;241m=\u001b[39m \u001b[38;5;241m4\u001b[39m \u001b[38;5;28;01melse\u001b[39;00m companies\n\u001b[1;32m     52\u001b[0m )\n\u001b[1;32m     54\u001b[0m \u001b[38;5;66;03m# 年份范围\u001b[39;00m\n\u001b[0;32m---> 55\u001b[0m min_year \u001b[38;5;241m=\u001b[39m \u001b[38;5;28mint\u001b[39m(fund_df[\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mfyear\u001b[39m\u001b[38;5;124m'\u001b[39m]\u001b[38;5;241m.\u001b[39mmin())\n\u001b[1;32m     56\u001b[0m max_year \u001b[38;5;241m=\u001b[39m \u001b[38;5;28mint\u001b[39m(fund_df[\u001b[38;5;124m'\u001b[39m\u001b[38;5;124mfyear\u001b[39m\u001b[38;5;124m'\u001b[39m]\u001b[38;5;241m.\u001b[39mmax())\n\u001b[1;32m     57\u001b[0m year_range \u001b[38;5;241m=\u001b[39m st\u001b[38;5;241m.\u001b[39msidebar\u001b[38;5;241m.\u001b[39mslider(\n\u001b[1;32m     58\u001b[0m     \u001b[38;5;124m\"\u001b[39m\u001b[38;5;124m选择财年范围\u001b[39m\u001b[38;5;124m\"\u001b[39m,\n\u001b[1;32m     59\u001b[0m     min_value\u001b[38;5;241m=\u001b[39mmin_year,\n\u001b[1;32m     60\u001b[0m     max_value\u001b[38;5;241m=\u001b[39mmax_year,\n\u001b[1;32m     61\u001b[0m     value\u001b[38;5;241m=\u001b[39m(max_year\u001b[38;5;241m-\u001b[39m\u001b[38;5;241m3\u001b[39m, max_year)\n\u001b[1;32m     62\u001b[0m )\n",
      "\u001b[0;31mValueError\u001b[0m: cannot convert float NaN to integer"
     ]
    }
   ],
   "source": [
    "# The first line in your snippet appears to be incomplete, I'll assume it's part of a plotly chart\n",
    "# g_line, use_container_width=True)\n",
    "\n",
    "# ---------- 气泡图：毛利率 vs ROE ----------\n",
    "if 'gross_margin' in latest_data.columns and 'roe' in latest_data.columns:\n",
    "    st.header(\"🍶 盈利能力护城河：毛利率 vs ROE\")\n",
    "    \n",
    "    # Filter out NaN values before creating the scatter plot\n",
    "    scatter_data = latest_data.dropna(subset=['gross_margin', 'roe', 'sale'])\n",
    "    \n",
    "    if not scatter_data.empty:\n",
    "        fig_scatter = px.scatter(\n",
    "            scatter_data, x='gross_margin', y='roe',\n",
    "            size='sale', color='company_name', text='company_name',\n",
    "            labels={'gross_margin': '毛利率 (%)', 'roe': 'ROE (%)'},\n",
    "            title=f\"{latest_year}年 毛利率 vs ROE（气泡大小 = 营业收入）\"\n",
    "        )\n",
    "        fig_scatter.update_traces(textposition='top center')\n",
    "        fig_scatter.add_hline(y=15, line_dash=\"dash\", line_color=\"gray\", annotation_text=\"ROE=15%\")\n",
    "        fig_scatter.add_vline(x=70, line_dash=\"dash\", line_color=\"gray\", annotation_text=\"毛利率=70%\")\n",
    "        st.plotly_chart(fig_scatter, use_container_width=True)\n",
    "\n",
    "# ---------- 股价归一化走势 ----------\n",
    "if not price_df.empty:\n",
    "    st.header(\"📈 股价走势对比\")\n",
    "    filtered_price = price_df[\n",
    "        (price_df['company_name'].isin(selected_companies)) &\n",
    "        (price_df['datadate'].dt.year >= year_range[0]) &\n",
    "        (price_df['datadate'].dt.year <= year_range[1])\n",
    "    ]\n",
    "    if not filtered_price.empty:\n",
    "        # Handle NaN values before pivoting\n",
    "        filtered_price = filtered_price.dropna(subset=['adj_close'])\n",
    "        \n",
    "        pivot = filtered_price.pivot_table(index='datadate', columns='company_name', values='adj_close')\n",
    "        # Handle any remaining NaN values in the pivot table\n",
    "        pivot = pivot.fillna(method='ffill').fillna(method='bfill')\n",
    "        \n",
    "        if not pivot.empty and pivot.iloc[0].notna().all():\n",
    "            normalized = pivot / pivot.iloc[0] * 100\n",
    "            fig_price = px.line(\n",
    "                normalized.reset_index().melt(id_vars='datadate', var_name='company_name', value_name='归一化股价'),\n",
    "                x='datadate', y='归一化股价', color='company_name',\n",
    "                labels={'datadate': '日期', '归一化股价': '股价 (首日=100)'}\n",
    "            )\n",
    "            st.plotly_chart(fig_price, use_container_width=True)\n",
    "\n",
    "# ---------- 数据导出 ----------\n",
    "st.header(\"📁 数据导出\")\n",
    "# Fill NaN values or convert to a suitable format before displaying\n",
    "filtered_fund_display = filtered_fund.fillna(\"N/A\")\n",
    "st.dataframe(filtered_fund_display.round(2), hide_index=True, use_container_width=True)\n",
    "\n",
    "# For CSV export, keep original values\n",
    "csv = filtered_fund.to_csv(index=False).encode('utf-8')\n",
    "st.download_button(\n",
    "    label=\"📥 下载筛选后数据 (CSV)\",\n",
    "    data=csv,\n",
    "    file_name=f\"baijiu_data_{year_range[0]}-{year_range[1]}.csv\",\n",
    "    mime=\"text/csv\"\n",
    ")\n",
    "\n",
    "st.markdown(\"---\")\n",
    "st.markdown(\"*本仪表板为 ACC102 Mini Assignment (Track 4) 作品，仅用于教育目的。*\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3ad1dc96-18ff-4bd4-8843-d8f5c242bc3b",
   "metadata": {},
   "outputs": [],
   "source": [
    "hello world"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "6af840a0-2ee4-4f60-9a7e-58bfb3a0a465",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1a40b31d-84ec-41e7-95fa-80f561573cd3",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a3bdc166-d978-4889-b788-607da45fe0b1",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
