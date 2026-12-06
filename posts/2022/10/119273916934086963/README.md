# Export excel java – How to write data into excel sheet using java

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2022-10-12T22:27:00.000-07:00
- **Last updated:** 2022-10-12T22:27:08.666-07:00
- **Labels:** Java
- **Original article:** [https://honeyvig.blogspot.com/2022/10/export-excel-java-how-to-write-data.html](https://honeyvig.blogspot.com/2022/10/export-excel-java-how-to-write-data.html)
- **Blogger post ID:** `119273916934086963`

---

- This JAVA program shows how to write to excel file. This program can generate .xls file from the program.

- It uses a External Jar file jxl.jar. You can download it here jxl.jar You have to add this to classpath

-
Project Structure in Eclipse

-
Write_to_excel_file_directly.java

```text
package com.chillyfacts.com;
import java.io.File;
import jxl.Workbook;
import jxl.write.*;
public class Write_to_excel_file_directly {
        public static void main(String[] args) throws InterruptedException {
        	WritableWorkbook wworkbook;
            try {
                  wworkbook = Workbook.createWorkbook(new File("D:\\test.xls"));
                  //Sheet name
                  WritableSheet wsheet = wworkbook.createSheet("First Sheet", 0);
                  int i=0;
                  int j=1;
                  i=0;
                  //row 1
                  Label label =new Label(i++, j, j+"");
                  wsheet.addCell(label);
                  label = new Label(i++, j, "11");
                  wsheet.addCell(label);
                  label = new Label(i++, j, "12");
                  wsheet.addCell(label);
                  label = new Label(i++, j, "13");
                  wsheet.addCell(label);
                  j++;
                  //row 2
                  i=0;
                  label = new Label(i++, j, j+"");
                  wsheet.addCell(label);
                  label = new Label(i++, j, "21");
                  wsheet.addCell(label);
                  label = new Label(i++, j,"22");
                  wsheet.addCell(label);
                  label = new Label(i++, j, "33");
                  wsheet.addCell(label);
                  j++;
                  wworkbook.write();
                  wworkbook.close();
                  System.out.println("fineshed");
            } catch (Exception e) {
            System.out.println(e);
			}
        }
}

```

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
