# Jessica Levin's Dual Thesis in Data Science and Politics

 (in progress...) 
 
For the data science portion of my thesis, I will be conducting a news media analysis. The purpose is to see how the news media has framed migrant healthcare access in Argentina.

These are the steps of the process, including the files and organization. Each script will have a detailed README.md at the top. 

This README will contain the overall steps in my news media analysis. 

### Overview
#### 1. Data Collection and Database Building
#### 2. Text classification: Model testing, training, and applying
#### 3. Analyze frames and key words and visualize results in R

### How to run model. It is configured to be run in the terminal. After cloning the repo, run

```
cd Text-Classification
python3 frame_classifyer.py
python3 apply_model.py
```

```
cd Data-Collection
```


### Organization Plan
To keep everything organized, I will use multiple folders for each step of the process. However this README.md (as of now) will be where I detail everything. 

### 1. Data Collection and Database Building
  #### a) search query
  I will use sources: Clarín, La Nacion, Pagina 12 and InfoBae

  To build i list of URLS, I will use these queries:
  -  site:https://www.lanacion.com.ar/ ("MIGRATION KEY WORDS") ("HEALTHCARE KEY WORDS") [TIME FRAME] 
  -  site:https://www.pagina12.com.ar/ ("MIGRATION KEY WORDS") ("HEALTHCARE KEY WORDS") TIME FRAME] 
  -  site:https://www.clarin.com/ ("MIGRATION KEY WORDS") ("HEALTHCARE KEY WORDS") [TIME FRAME]
  -  site:https://www.infobae.com/ ("MIGRATION KEY WORDS") ("HEALTHCARE KEY WORDS") (ARGENTINA KEY WORDS) [TIME FRAME]

 #### b) collect list of article URLS for scraping

 I then open developer tools -> console tab and paste "copy([...document.querySelectorAll('#search a:has(h3)')].map(a => a.href).join('\n'))" 
 Next I filter out unwanted data articles.

 #### c) run python scraper on spreadsheet of URLs

 #### d) double check date and author and do clean up as needed



### 2. Text classification: Model testing, training, and applying
  ##### a) First I had labeled 40 articles, 20 selected randomly from each time period

  ##### b) then i ran log_regression.py to train and test the model

  ##### c) finally I ran apply_model.py to apply the frames to the remaining paragraphs


### 3. Analyze frames and key words in R
 ##### a) Look through articles and label as opinion or straight news reporting.
  
I hand sorted through the 145 articles to pull out articles that were of an opinion piece format and noted their stance in the opinions.csv file.

  #### b) hand label prominent voices in the media
  
  I used R to find how many names were mentioned in at least two different news media articles.
  Then I had googled the names of the people and noted their occupation in people.csv. 


  #### c) overall analysis in R
  
  Using the "overall_analysis.csv" file in R, I cleaned, organized and visualized the data.

  
