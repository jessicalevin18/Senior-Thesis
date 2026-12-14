# Jessica Levin's Dual Thesis in Data Science and Politics 

For the data science portion of my thesis, I will be conducting a media analysis on framing or dimensions. The purpose is to see how the media has framed the issue of foreign healthcare access in Argentina.

These are the steps of the process, including the files and organization. Each script will have a detailed README.md at the top. 

### Organization Plan
To keep everything organized, I will use multiple folders for each step of the process. However this README.md (as of now) will be where I detail everything. 

### 1. Data Collection and Database Building
  #### a) search query
  I will use sources: Clarín, La Nacion, Pagina 12 and InfoBae

  I will tenatively use the time frames [March 01 2025 to July 31 2025] AND [October 01 2017 to February 28 2018]* this may change if there are too many sources

  To build i list of URLS, I will use these queries:
  -  site:https://www.lanacion.com.ar/ ("MIGRATION KEY WORDS") ("HEALTHCARE KEY WORDS") [TIME FRAME] -> 49 results
  -  site:https://www.pagina12.com.ar/ ("MIGRATION KEY WORDS") ("HEALTHCARE KEY WORDS") TIME FRAME] -> issues because messed up times for 2015, 60 results 2025
  -  site:https://www.clarin.com/ ("MIGRATION KEY WORDS") ("HEALTHCARE KEY WORDS") [TIME FRAME]
  -  site:https://www.infobae.com/ ("MIGRATION KEY WORDS") ("HEALTHCARE KEY WORDS") (ARGENTINA KEY WORDS) [TIME FRAME] 
    
  time frames:
  -  after:2025-03-01 before:2025-07-31
  -  after:2017-10-01 before:2018-05-30

This was my original timeline, but only obtained about 70 articles total, so I expanded my search to
  - after:2024-10-01 before:2026-07-31
  - after:2017-10-01 before:2019-07-31

the time periods between are:
  - after:2024-10-01 before:2025-03-01 AND after:2025-07-31 before:2026-06-01
  - after:2018-05-30 before:2019-07-31

with this bigger timeline, i will be more strict, and just do things that explicitly relate, allowing me to move faster.

used 'verbatim' setting and turned off personalization
 
List of key words / key phrases: 
I am using neutral terms and different wordings so things are caught
MIGRATION KEY WORDS: ("extranjeros" OR "extranjero" OR "inmigrantes" OR "inmigrante" OR "migrante" OR "migrantes" OR "no residentes" OR "migratoria")
HEALTHCARE KEY WORDS: ("hospitales" OR "hospital" OR "atención médica" OR "sistema de salud" OR "salud pública" OR "seguro de salud" OR "seguro médico" OR "el servicio de salud")
ARGENTINA KEY WORDS: ("argentina" OR "milei" OR "jujuy" OR "salta" OR "buenos aires" OR "Macri" OR "CABA") 


 #### b) results from search query

 La Nacion
 - 289 results. let me get 180. reduced to 15 upon reviewing

 #### b) collect list of article URLS for scraping

 I then open developer tools -> console tab and paste "copy([...document.querySelectorAll('#search a:has(h3)')].map(a => a.href).join('\n'))" 

  
