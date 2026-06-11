# Document Converter
I created this project as a fork of [microsoft/markitdown](https://github.com/microsoft/markitdown) to improve the file conversion process. I added support for more file types and improved the overall performance.
## Installation
To install the Document Converter, use pip: `pip install 'document-converter[all]'`.
## Usage
### Command-Line
`document-converter path-to-file.pdf > document.md`
You can also pipe content: `cat path-to-file.pdf | document-converter`
## What I changed
I improved the conversion process by adding support for more file types and optimizing the code for better performance. I also added a new feature to handle large files more efficiently.
## Acknowledgements
Big thanks to the maintainers of [microsoft/markitdown](https://github.com/microsoft/markitdown) -- this project started as a fork of their work and I built on top of it.