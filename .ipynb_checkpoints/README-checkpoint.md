# KDKMP Sentiment Analysis

This project aims to perform Sentiment Analysis on public opinions regarding the launch of the new Indonesian government program, "Koperasi Desa/Kelurahan Merah Putih" (KDMP). The data used consists of public comments on the TikTok platform.

## Repository Contents
- `data/` : This folder stores the raw dataset containing TikTok comments about the KDMP program.
- `sentiment_analysis.ipynb` : The main Jupyter Notebook that contains the entire project pipeline, including data loading, text preprocessing, Word Cloud generation, and sentiment classification using a language model.
- `report.md` : The complete analysis report containing the background, purposes, methods, result and discussion, and conclusion of the project.
- `wordcloud.png` : The Word Cloud visualization image.
- `sentiment.png` : The bar chart image for the Sentiment Analysis distribution.

## Instructions for Use
1. Install all required dependencies: `pandas`, `numpy`, `matplotlib`, `wordcloud`, `transformers`, `torch`.
2. Run the cells in `sentiment_analysis.ipynb` to process the data and generate the sentiments and visualizations.
3. To view the conclusion of the data findings, please read the `report.md` file.
