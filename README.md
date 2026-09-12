# 🦠 COVID-19 Mortality — What Actually Drives It?

A data-analysis project investigating the drivers of **COVID-19 mortality** across countries. It starts from a provocative hypothesis about smoking and ends with a more nuanced, data-backed conclusion.

Uses **pandas** for wrangling, **plotly / seaborn** for visualization, **folium** for maps, and **scikit-learn** for modeling.

---

## ❓ The question

> **Did smoking contribute to higher COVID-19 case counts and mortality?** And more broadly — what factors best explain a country's mortality rate?

---

## 🔎 Approach

1. Study how the **mortality rate evolves** with confirmed cases (a confirmed case ≠ a death, so the ratio matters).
2. Rank countries and continents by total cases and by mortality rate.
3. Test the **smoking hypothesis** by correlating national smoking rates with mortality.
4. Bring in **age** as an alternative explanatory factor.

---

## 💡 Key findings

- 🌎 **North America (largely the USA) dominates total case counts**, well above other continents; Asia also saw very high case volumes.
- 🧮 **Case count and mortality rate broadly move together**, but the relationship is far from clean.
- 🚬 **Smoking has only a slight positive correlation with mortality** — present, but minor. Notably, **no North American country appears in the top-20 mortality-rate list**, which weakens the smoking story.
- 👵 **Age is the far stronger driver.** The analysis concludes that population age structure explains mortality much better than smoking rate.

> Conclusion: the intuitive "smoking → more deaths" hypothesis holds only weakly; **age is the dominant factor** in COVID-19 mortality across countries.

---

## 📊 Data

An international COVID-19 dataset (confirmed cases, deaths, per-country indicators) combined with smoking-rate and demographic data. The notebook documents the full cleaning and feature-selection process.

---

## 🚀 Run it

```bash
pip install -r requirements.txt
jupyter notebook notebooks/covid_mortality_analysis.ipynb
```

> Outputs were cleared to keep the notebook lightweight — run the cells to regenerate the charts and maps.

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![Folium](https://img.shields.io/badge/Folium-77B829?style=flat-square)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)

Python · pandas · plotly · seaborn · folium · scikit-learn

---

## 📚 What this project demonstrates

- Framing and **testing a hypothesis** with real-world data
- Data cleaning, feature selection, correlation analysis
- **Geospatial visualization** (folium) and interactive charts
- Reaching a **nuanced, evidence-based conclusion** rather than confirming the first guess

---

## 📄 License

Released under the [MIT License](LICENSE).
