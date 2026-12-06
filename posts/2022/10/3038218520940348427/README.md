# Convert image to text using CMD Command Prompt, Tesseract Optical Character Recognition (OCR)

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-21T08:22:00.002-07:00
- **Last updated:** 2022-10-21T08:22:26.017-07:00
- **Labels:** command prompt, ocr, PHP
- **Original article:** [https://honeyvig.blogspot.com/2022/10/convert-image-to-text-using-cmd-command.html](https://honeyvig.blogspot.com/2022/10/convert-image-to-text-using-cmd-command.html)
- **Blogger post ID:** `3038218520940348427`

---

1.Download and Install the Tesseract ‘tesseract-ocr-setup-3.02.02.exe’.

Install in any location you want,

```text
Eg. C:\OCR
```

2.After installing verify all the below files are available in the
installed directory, we are going to use tesseract.exe for the
operation.

3.Collect the image and save that we need to OCR to any location in the PC

```text
Eg: C:\Image_to_OCR.jpg
```

4.Open Command Prompt CMD in Administrator mode,

5.The Command to execute the OCR is,

```text
tesseract <imagename> <outputname>
```

Where <imagename> you want to give the path of image and
<outputname> you want to give path of output text file. Note that
the out put is always text file as from Tesseract Documentation.

So the command for our testing will be,

```text
"C:\OCR\tesseract" "C:\Image_to_OCR.jpg" "C:\out"
```

6.Now run the command in CMD

7.Now it will create an output file in C: as out.txt

8.The possible error which I got on testing was Cannot Open input file. It was caused when I missed to give the image name ,

```text
Tesseract Open Source OCR Engine v3.02 with Leptonica
Cannot open input file:
```

ie. “C:\OCR\tesseract” “C:\ ” “C:\out”

Or

“C:\OCR\tesseract” “C:\out”

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
