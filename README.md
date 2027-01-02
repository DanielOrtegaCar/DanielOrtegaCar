<img src="assets/banner.svg" width="100%" alt="Daniel Ortega, Computer Engineer. I like to build software and automate things. A row of palafitos, the colourful stilt houses of Chiloé, reflected in the water.">

I'm a **computer engineer**. I enjoy computing, building software, and **automating** work that people would otherwise do by hand.

At **Forestal Arauco** I design and build Python systems that turn drone, LiDAR, and satellite data into measurements people use in the field: data pipelines, model training, APIs, tests, containers, and automated jobs on Google Cloud. I also build AI agents and MCP tools that answer questions about complex data in natural language.

**[LinkedIn](https://www.linkedin.com/in/daniel-antonio-ortega-carcamo)** · **[Email](mailto:danielortegacarcamo@gmail.com)** · Chiloé, Chile

## National AI Award, 1st place

**[Premio Chile PotencIA 2025](https://www.latercera.com/tendencias/noticia/como-la-ia-esta-mejorando-chile-los-4-ganadores-del-premio-nacional-de-inteligencia-artificial/)**, Large Enterprises category. A team award for **Harvest Quality** at Forestal Arauco, which I accepted on the project's behalf. The system uses drones and deep learning to find and measure commercial timber left on the ground after harvest.

| 37% less | 60,000+ m³ |
|:---|:---|
| commercial timber waste, on average | commercial timber recovered |

Also: **[Roberto Ovalle Aguirre Award](https://www.iing.cl/wp-content/uploads/2022/10/Premiados-ROA-todos-al-2022.xlsx-copia.pdf)**, Instituto de Ingenieros de Chile.

<img src="assets/tejuelas-1.svg" width="100%" alt="">

## What I build

- **Automation.** Jobs that run on a schedule or when new data arrives, from drone flights to daily newspapers.
- **Data pipelines.** Resumable and cached processing of large point clouds, imagery, and GPS data.
- **ML in production.** Training, evaluation, and containerized inference on Vertex AI.
- **Agents and APIs.** LangGraph agents, MCP servers, and FastAPI services over BigQuery and DuckDB.
- **Performance and reliability.** Numba and GPU optimization, Pytest suites, and regression tests when rewriting legacy code.

<img src="assets/tejuelas-2.svg" width="100%" alt="">

## Projects you can open

Personal projects built on public data about Chile. Each one runs in the browser with no server, and is tested and deployed with GitHub Actions.

### How much closer will a bridge bring Chiloé?

<a href="https://danielortegacar.github.io/chiloe-connectivity-observatory/en/"><img src="assets/chiloe.jpg" width="100%" alt="Map of Chiloé showing in ochre the people who would be within 90 minutes of Puerto Montt Hospital with the Chacao Bridge."></a>

A simulator that compares today's ferry with the future Chacao Bridge. In the model, Puerto Montt to Castro drops from 3 h 23 min to 2 h 30 min, and 13,800 to 35,400 more people would live within 90 minutes of the regional hospital. It joins OpenStreetMap, the 2024 Census, and traffic counts, runs 2,000 simulations to measure uncertainty, and is checked against two routing engines.

**[Open the simulator](https://danielortegacar.github.io/chiloe-connectivity-observatory/en/)** · **[Two-minute summary](https://danielortegacar.github.io/chiloe-connectivity-observatory/en/case.html)** · **[Code](https://github.com/DanielOrtegaCar/chiloe-connectivity-observatory)** (Python, DuckDB-Wasm, React, MapLibre)

### More maps, in Spanish

<table>
<tr>
<td width="33%" valign="top"><a href="https://danielortegacar.github.io/licencias-chile-db/"><img src="assets/licencias.jpg" width="100%" alt="Page that shows the price of a driving licence in each Chilean municipality."></a></td>
<td width="33%" valign="top"><a href="https://danielortegacar.github.io/mapa-metal-chileno/"><img src="assets/metal.jpg" width="100%" alt="Map of Chile with one spike per municipality, as tall as its number of metal bands."></a></td>
<td width="33%" valign="top"><a href="https://danielortegacar.github.io/dptos_conce/"><img src="assets/conce.jpg" width="100%" alt="Satellite map of Concepción with streets coloured by travel time and a route from an apartment."></a></td>
</tr>
<tr>
<td valign="top"><b>What a driving licence costs</b><br>Every municipality sets its own price. This pipeline finds the bylaws, reads them with OCR when scanned, and links each price to its source. 128 of 346 municipalities validated so far.<br><br><a href="https://danielortegacar.github.io/licencias-chile-db/">Open</a> · <a href="https://github.com/DanielOrtegaCar/licencias-chile-db">Code</a><br>Python, DuckDB, OCR</td>
<td valign="top"><b>Chilean metal bands</b><br>3,922 bands by municipality, subgenre, and status, merged from public music databases, with the places that sound different from the rest of the country.<br><br><a href="https://danielortegacar.github.io/mapa-metal-chileno/">Open</a> · <a href="https://github.com/DanielOrtegaCar/mapa-metal-chileno">Code</a><br>Python, JavaScript, Leaflet</td>
<td valign="top"><b>Where to live in Concepción</b><br>Compares apartments by rent, travel time at each hour, and nearby services. Listings and traffic are sample estimates.<br><br><a href="https://danielortegacar.github.io/dptos_conce/">Open</a> · <a href="https://github.com/DanielOrtegaCar/dptos_conce">Code</a><br>TypeScript, Leaflet, Python</td>
</tr>
</table>

<img src="assets/tejuelas-3.svg" width="100%" alt="">

## Work, from orbit to ground

### Satellite

- **Plantation anomaly detection.** Sentinel-2 time series compared with each pixel's expected seasonal cycle.

### Aircraft

- **Tree-by-tree inventory.** Re-engineered a LiDAR point cloud pipeline, adapted it to the cloud, and validated it against field plots.
- **Forest road detection.** U-Net segmentation of roads under the canopy, using terrain relief alone.
- **Understory index.** Occupancy metrics from LiDAR point clouds, accelerated with Numba.
- **Hyperspectral processing.** Raw VNIR/SWIR data to reflectance: calibration, atmospheric correction, and mosaicking.

### Drone

- **Log pile measurement.** Instance segmentation (RF-DETR, Mask R-CNN) to detect piles and estimate volume and log diameter.
- **Drone image volumetric estimation.** Image segmentation recovering 1–3% of harvest volume (~USD 7M).
- **DJI Zenmuse L1/L3 processor.** Raw sensor data to georeferenced point clouds and terrain models, without DJI Terra.
- **Harvest Quality** (team project). Waste reporting, data integration, and flight automation.

### Ground: agents and automation

- **Forest cartography agent.** Main author of the first version: natural-language queries, spatial analysis, and maps with LangGraph, Claude, and DuckDB.
- **MCP tools.** Plantation, volume, and LiDAR coverage tools for a shared team platform.
- **Newspaper monitoring.** Daily extraction of legal notices with Document AI and Gemini.

<details>
<summary><b>Earlier work</b></summary>

- **Data ingestion pipelines.** Python and Postman.
- **Automated PDF reporting.** Connected to multiple APIs.
- **Geoprocess automation.** DEM correction, compression, and optimized loading.
- **Immigration news web scraping.** Structured datasets for analysis.

</details>

<img src="assets/tejuelas-4.svg" width="100%" alt="">

## Tools

- **Software:** Python, SQL, FastAPI, Pytest, Git, Docker, Podman
- **Cloud:** Google Cloud, Vertex AI, Cloud Run, Cloud Functions, Kubernetes, Argo
- **Data:** BigQuery, DuckDB, Parquet, Zarr, Pandas, NumPy, Numba
- **AI:** PyTorch, TensorFlow, scikit-learn, LangGraph, LangChain, MCP, Claude, Gemini
- **Geospatial:** GDAL, GeoPandas, QGIS, ArcGIS, Google Earth Engine

## Experience

**R&D Engineer — Forestal Arauco** `2021 – Present`  

- Design and build computer vision and LiDAR pipelines in Python, from data preparation to containerized jobs on Vertex AI.
- Automated cloud workflows with Cloud Run, Cloud Functions, and Cloud Scheduler.
- Re-engineered an inherited LiDAR codebase: bug fixes, tests, version control, and GPU inference in the cloud.
- Main author of the first version of an AI agent for forest cartography (LangGraph, FastAPI, DuckDB).
- Member of the team that won Premio Chile PotencIA 2025.

**R&D Consultant — Forestal Arauco** `2019 – 2021`  
Computer vision algorithms and automated GIS workflows.

**Independent Consultant** `2019 – 2020`  
Web scraping and automated reporting on immigration news.

**Internship — Sistemas Modulares de Computación SpA** `2018 – 2019`  
Shift management system with C# and SQL Server.

## Education

- [MSc. Computer Science – Universidad de Concepción](https://drive.google.com/file/d/1CXcYmsK7bv266SqPwp0-T3aYUqolE2XW/view?usp=sharing) (2019–2021)
- [BSc. Computer Engineering – Universidad de Concepción](https://drive.google.com/file/d/1quSYldD_s-UdmV3hlkfWuf_EfBJ43VxW/view?usp=sharing) (2014–2019)

## Certifications

- [Google Cloud Digital Leader](https://www.credly.com/badges/90e8221b-736b-415d-83c6-3132b27d1223/public_url)
- [Google Associate Cloud Engineer](https://www.credly.com/badges/a232b8eb-263d-4afa-b823-d8e16469d33b/public_url)
- [Google Professional Machine Learning Engineer](https://www.credly.com/badges/6bbae3c3-bc6f-4add-b825-e93afb306d64/public_url)
- [Architecting with Google Kubernetes Engine](https://www.coursera.org/account/accomplishments/specialization/certificate/UXERM42Q2VX9)
- [SRE and DevOps Engineer with Google Cloud](https://www.coursera.org/account/accomplishments/specialization/certificate/69WGKS9CP2AX)
- [Big Data and Machine Learning Fundamentals](https://www.cloudskillsboost.google/public_profiles/7d65c009-c16c-41da-abb9-6385d88311da/badges/3137317)
- [DeepLearning.AI TensorFlow Developer](https://www.coursera.org/account/accomplishments/specialization/certificate/PGZEM3769UX3)
- [Spatial Data Science and Applications](https://www.coursera.org/account/accomplishments/certificate/ZW3KNJPRQUEK)
- [High-Performance Computing with Python 3.x](https://www.udemy.com/certificate/UC-819df40f-725d-4b29-a711-b56fc78e2144/)

<img src="assets/tejuelas-1.svg" width="100%" alt="">

Open to projects in software development, automation, and AI, in any field. **[Write to me](mailto:danielortegacarcamo@gmail.com)**.

<img src="assets/lancha.svg" width="100%" alt="A lancha chilota, the traditional sailing boat of Chiloé, Chile.">
