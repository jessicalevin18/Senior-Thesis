# Framing Migrant Healthcare Access in Buenos Aires, Argentina
## Jessica Levin's Dual Thesis in Data Science and Politics: News Media Analysis Code

For the data science portion of my thesis, I will be conducting a news media analysis. The purpose is to see how the news media has framed migrant healthcare access in Argentina.

### Overview of Each Step 
### 1. Data Collection and Database Building (under Data-Collection folder)
### 2. Frame classification: Model testing, training, and applying (under Frame-Classification folder)
### 3. Analyze frames and key words and visualize results in R (under R-Analysis folder)

------------------------



### Details of Each Step 
### 1. Data Collection and Database Building 
#### A) Collecting Articles
- To build a list of URLS, I will use these queries:
  -  site:[SITE NAME] ("MIGRATION KEY WORDS") ("HEALTHCARE KEY WORDS") [TIME FRAME] 
- On each google search page I opened developer tools and then used the command to help me more easily copy and paste the list of URLs into a spreadsheet
  ```
  copy([...document.querySelectorAll('#search a:has(h3)')].map(a => a.href).join('\n'))
  ```
- After filtering out unrelated articles, I obtain a list of article URLs. This list of URLS is [URL_input.csv](Data-Collection/URL_input.csv)
#### B) Run Scraper
- To run the scraper on the list of URLs in the terminal, after cloning this repo, run
   - where "URL_input.csv" and "articles_output.csv" can be swapped out for preferred name of input and output files.
```
cd Data-Collection
python3 scrape_articles.py URL_input.csv articles_output.csv
```
#### C) Hand Clean
- I then went though and tested a few articles to make sure everything was correct.
- I noticed some inconsistencies with dates so I had checked and corrected date too.
- I also used google sheet scripts to separate articles into paragraphs.
  
### 2. Frame classification: Model testing, training, and applying
#### A) First, I hand labeled 40 articles, 20 selected randomly from each time period
- 1 indicates background info, 2 is reciprocity, and 3 is resource scarcity framing
- My hand labeled paragraphs are in the file [labeled.csv](Frame-Classification/labeled.csv)

#### B) Next I trained and tested the frame classifier
- Run logistic regression model with this command
   - "labeled.csv" can be swapped for name of hand-labeled paragraphs
```
cd Frame-Classification
python3 train_test.py labeled.csv
```
- The model then outputs a csv that contains which predictions both the training and test split were true or false [predictions_all.csv](Frame-Classification/predictions_all.csv)
#### C) Apply model to the rest of the articles
- Finally I applied the model to the rest of the paragraphs with this command
   - "new_paragraphs.csv" is the rest of the paragraphs in the corpus, "new_predictions.csv" is the name of the output file
```
python3 apply_model.py new_paragraphs.csv new_predictions.csv
```

### 3. Analyze frames and key words and visualize results in R
#### A) Look through articles and label as opinion or straight news reporting.
  - I hand sorted through the 145 articles to pull out articles that were of an opinion piece format and noted their stance for table 3.
#### B) hand label prominent voices in the media
  - I used R to find how many names were mentioned in at least two different news media articles. Then I googled the names of the people and noted their occupation in [relevant_people.csv](R-Analysis/data/relevant_people.csv)
#### C) Overall Analysis in R
  - Using the [News_Media_Analysis](R-Analysis/News_Media_Analysis.Rmd) file in R, I cleaned, organized and visualized the data.
  - The knitted PDF is [here](R-Analysis/Knitted_R_File.pdf)
