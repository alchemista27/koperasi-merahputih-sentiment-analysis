# Sentiment Analysis of "Koperasi Desa/Kelurahan Merah Putih" (KDMP) Program

## Background
The "Koperasi Desa/Kelurahan Merah Putih" (KDMP) is a newly launched program by the Indonesian government. The public has shared various opinions regarding this program across multiple social media platforms, including TikTok. This report is structured to evaluate the public sentiment and response towards this program based on the collected comments.

## Purposes
The objectives of this analysis are:
1. To perform data preprocessing and cleaning on TikTok comments related to the KDMP program (e.g., removing mentions, emojis, hashtags, etc.).
2. To generate a Word Cloud visualization to identify the most frequently used words and main topics in the comments.
3. To predict the Sentiment Analysis (Positive, Neutral, and Negative) on the collected data.

## Methods
The dataset used comes from a collection of public TikTok comments (in JSON or XLSX format) located in the data directory. The analysis steps include:
- **Data Preprocessing**: Text cleaning which involves normalization to lowercase, and the removal of hashtags, mentions, URLs, special characters, and irrelevant spaces.
- **Text Visualization**: Building a *Word Cloud* visualization using the cleaned text collection to discover the main keywords.
- **Sentiment Prediction**: Utilizing an Indonesian pre-trained NLP transformer model, specifically `w11wo/indonesian-roberta-base-sentiment-classifier` from Hugging Face, to classify the sentiment of each comment (Negative, Neutral, Positive).

## Result and Discussion
During the sentiment prediction experiment with the first 1000 comment data samples, the following distribution was obtained:
- **Negative**: 524 comments
- **Neutral**: 320 comments
- **Positive**: 156 comments

Here is the *Word Cloud* visualization of the words heavily used by netizens:
![Word Cloud](/home/alchemista/projects/kdkmp-sentiment/wordcloud.png)

Here is the distribution chart of the sentiment results:
![Sentiment Analysis](/home/alchemista/projects/kdkmp-sentiment/sentiment.png)

**Discussion**:
The prediction results from the model show that more than half of the comment samples (about 52.4%) have a negative sentiment. Meanwhile, comments with a positive sentiment are at the smallest proportion. This indicates that the public perception (especially among TikTok users) tends to be doubtful, pessimistic, or unsupportive of the details/implementation of the KDMP program at its launch.

## Conclusion
From the sentiment analysis results above, it can be concluded that the "Koperasi Desa/Kelurahan Merah Putih" program currently receives a largely negative response from the TikTok public. The government and organizers need to consider re-evaluating their public communication, execution, or clarity of information so that this program can be better accepted by the community and the public sentiment can become more positive in the future.
