# Read File Line by Line using Golang

- **Blog:** Honey Vig Web Developer Ajax,Jquery, ASP, PHP, dotNET
- **Published:** 2023-04-11T23:26:00.002-07:00
- **Last updated:** 2023-04-11T23:26:38.799-07:00
- **Labels:** None
- **Original article:** [https://honeyvig.blogspot.com/2023/04/read-file-line-by-line-using-golang.html](https://honeyvig.blogspot.com/2023/04/read-file-line-by-line-using-golang.html)
- **Blogger post ID:** `7061953188871982972`

---

### Step1: How to Read File in Golang

The **Go** programming language has `bufio` package to read the text by lines or words from a file. We will use `bufio` package to read the file. We will create Go file `main.go` and import necessary packages.

```text
package main

import (
	"bufio"
	"fmt"
	"log"
	"os"
)
```

### Step2: Read File Line By Line in Golang

Now we will create a text file **text.txt** and open file using `os.Open()` function and it returns pointer of type file. We will read file using `bufio.NewScanner()` and then read line by line with `fileScanner.Split(bufio.ScanLines)`.  Then we will loop through lines to append text into variable and finaly loop through to each lines to print each line data.

```text
func main() {
	readFile, err := os.Open("test.txt")

	if err != nil {
		log.Fatalf("failed to open file: %s", err)
	}

	fileScanner := bufio.NewScanner(readFile)
	fileScanner.Split(bufio.ScanLines)
	var fileTextLines []string

	for fileScanner.Scan() {
		fileTextLines = append(fileTextLines, fileScanner.Text())
	}

	readFile.Close()

	for _, eachline := range fileTextLines {
		fmt.Println(eachline)
	}
}
```

### Step3: Complete Code to Read File Line by Line using Go

Here is complete code of go file `main.go` to read file data line by line. Just run this file to get desired output.

```text
package main

import (
	"bufio"
	"fmt"
	"log"
	"os"
)
func main() {
	readFile, err := os.Open("test.txt")

	if err != nil {
		log.Fatalf("failed to open file: %s", err)
	}

	fileScanner := bufio.NewScanner(readFile)
	fileScanner.Split(bufio.ScanLines)
	var fileTextLines []string

	for fileScanner.Scan() {
		fileTextLines = append(fileTextLines, fileScanner.Text())
	}

	readFile.Close()

	for _, eachline := range fileTextLines {
		fmt.Println(eachline)
	}
}
```

### Step4: Run Read File Line by Line using Go Example

Now finally we will run our `main.go` file with above code using go run command to read file line by line and display data.

```text
C:\golang>go run main.go
```

We will see the read text file data line by line as output on console.

---

_Archived from the public Blogger feed. The original Blogger article remains the canonical source._
