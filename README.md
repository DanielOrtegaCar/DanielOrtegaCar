<img src="assets/banner.svg" width="100%" alt="Daniel Ortega, Computer Engineer. I like to build software and automate things. A forest drawn as a LiDAR point cloud, coloured by height.">

I'm a **computer engineer**. I enjoy computing, building software, and **automating** work that people would otherwise do by hand.

At **Forestal Arauco** I design and build Python systems that turn drone, LiDAR, and satellite data into measurements people use in the field: data pipelines, model training, APIs, tests, containers, and automated jobs on Google Cloud. I also build AI agents and MCP tools that answer questions about complex data in natural language.

**[LinkedIn](https://www.linkedin.com/in/daniel-antonio-ortega-carcamo)** · **[Email](mailto:danielortegacarcamo@gmail.com)** · Chiloé, Chile

## National AI Award, 1st place

**[Premio Chile PotencIA 2025](https://www.latercera.com/tendencias/noticia/como-la-ia-esta-mejorando-chile-los-4-ganadores-del-premio-nacional-de-inteligencia-artificial/)**, Large Enterprises category. A team award for **Harvest Quality** at Forestal Arauco, which I accepted on the project's behalf. The system uses drones and deep learning to find and measure commercial timber left on the ground after harvest.

| 37% less | 60,000+ m³ |
|:---|:---|
| commercial timber waste, on average | commercial timber recovered |

Also: **[Roberto Ovalle Aguirre Award](https://www.iing.cl/wp-content/uploads/2022/10/Premiados-ROA-todos-al-2022.xlsx-copia.pdf)**, Instituto de Ingenieros de Chile.

<img src="assets/terrain.svg" width="100%" alt="">

## What I build

- **Automation.** Jobs that run on a schedule or when new data arrives, from drone flights to daily newspapers.
- **Data pipelines.** Resumable and cached processing of large point clouds, imagery, and GPS data.
- **ML in production.** Training, evaluation, and containerized inference on Vertex AI.
- **Agents and APIs.** LangGraph agents, MCP servers, and FastAPI services over BigQuery and DuckDB.
- **Performance and reliability.** Numba and GPU optimization, Pytest suites, and regression tests when rewriting legacy code.

<img src="assets/terrain.svg" width="100%" alt="">

## Try one: where to live in Concepción

<a href="https://danielortegacar.github.io/dptos_conce/"><img src="assets/dptos_conce.jpg" width="100%" alt="Satellite map of Concepción with streets coloured by travel time, a route from an apartment to two destinations, and a panel with its costs and nearby services."></a>

A web map that compares apartments by rent, travel time at each hour, and nearby schools, supermarkets, and pharmacies. Routes are computed in the browser over the OpenStreetMap street network, with no server. The listings and traffic levels shown are sample estimates, and the interface is in Spanish.

**[Open the map](https://danielortegacar.github.io/dptos_conce/)** · **[Code](https://github.com/DanielOrtegaCar/dptos_conce)** (TypeScript, Leaflet, Python, GitHub Actions)

<img src="assets/terrain.svg" width="100%" alt="">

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

<img src="assets/terrain.svg" width="100%" alt="">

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

<img src="assets/terrain.svg" width="100%" alt="">

Open to projects in software development, automation, and AI, in any field. **[Write to me](mailto:danielortegacarcamo@gmail.com)**.
