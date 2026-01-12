# Step 16

## What I did
1. Opened the URL from Step 15 in the browser:

```
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/b07f119a01628344bc7c5ce0df1349c21cb3be7bb719122792484a8e3226f0d8
```
2. The browser automatically downloaded a Word document named step_16.docx with the visible text:
```
HI KHOLOUD IBRAHIM!
Welcome to Step 16!



Hint for step 16:
1.	A word document hides a whole world!
2.	The 'x' in .docx means 'xml'
3.	some XML elements are not visible, like here -><-
```

## Solution Process
## Step 1 – Identify the File Type
1. Checked the magic bytes of the file by this command: head -c 4 step_16.docx | xxd
2. The output started with:
```
ep_16.docx | xxd
00000000: 504b 0304                                PK..
```
3. This sequence is the magic number of a docx:
```
504b0304 (PK = ZIP format)
```

## Step 2 – Extract DOCX as ZIP
1. Renamed the file:
```
mv step_16.docx step_16.zip
```
2. Extracted it using any ZIP tool or a script (adm-zip in Node.js).
```
unzip step_16.zip -d step_16_extracted
```
3. Found the internal structure:
```
Archive:  step_16.zip
  inflating: step_16_extracted/[Content_Types].xml  
  inflating: step_16_extracted/_rels/.rels  
  inflating: step_16_extracted/docProps/app.xml  
  inflating: step_16_extracted/docProps/core.xml  
  inflating: step_16_extracted/word/document.xml  
  inflating: step_16_extracted/word/_rels/document.xml.rels  
  inflating: step_16_extracted/word/settings.xml  
  inflating: step_16_extracted/word/styles.xml  
  inflating: step_16_extracted/word/numbering.xml  
  inflating: step_16_extracted/word/theme/theme1.xml  
  inflating: step_16_extracted/word/fontTable.xml  
  inflating: step_16_extracted/word/webSettings.xml  
  ```

## Step 3 – Analyze document.xml
1. Opened word/document.xml in a text editor.
2. Visible text matched what was seen in Word:
 ```
HI KHOLOUD IBRAHIM!
Welcome to Step 16!

Hint for step 16:
1.	A word document hides a whole world!
2.	The 'x' in .docx means 'xml'
3.	some XML elements are not visible, like here -><-
 ```

## Step 4 – Search for Hidden Text
1. Searched for <w:vanish/> tags in the XML, which indicate hidden Word text. 
2. Found:
```
<w:r>
  <w:rPr><w:vanish/></w:rPr>
  <w:t>next=db8e962476c46c22fa6036746139fc38fba72d7f4a5898eddebb8c9e77a1a488</w:t>
</w:r>
```

## Step 5 – Revealed Content
**Hash for Step 17:**
```
db8e962476c46c22fa6036746139fc38fba72d7f4a5898eddebb8c9e77a1a488
``` 

This hash is used to access the next challenge:
---
https://ci.mines-stetienne.fr/courses/data/treasure-hunt/db8e962476c46c22fa6036746139fc38fba72d7f4a5898eddebb8c9e77a1a488
---