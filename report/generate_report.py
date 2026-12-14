from pathlib import Path
import csv
import html

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Table,
    TableStyle,
    KeepTogether,
    HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

REPORT_DIR = BASE_DIR / "report"
DATA_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "outputs" / "query_results"

REPORT_DIR.mkdir(exist_ok=True)

PDF_FILE = REPORT_DIR / "Business_Sales_SQL_Analysis_Report.pdf"


# ==========================================================
# 2. FONT CONFIGURATION
# ==========================================================

FONT_FOLDER = Path("C:/Windows/Fonts")

font_files = {
    "TimesNew": FONT_FOLDER / "times.ttf",
    "TimesNew-Bold": FONT_FOLDER / "timesbd.ttf",
    "TimesNew-Italic": FONT_FOLDER / "timesi.ttf",
    "TimesNew-BoldItalic": FONT_FOLDER / "timesbi.ttf"
}

if all(path.exists() for path in font_files.values()):

    for font_name, font_path in font_files.items():
        pdfmetrics.registerFont(
            TTFont(font_name, str(font_path))
        )

    FONT = "TimesNew"
    BOLD = "TimesNew-Bold"
    ITALIC = "TimesNew-Italic"

else:

    FONT = "Times-Roman"
    BOLD = "Times-Bold"
    ITALIC = "Times-Italic"


# ==========================================================
# 3. DOCUMENT CONFIGURATION
# ==========================================================

doc = SimpleDocTemplate(
    str(PDF_FILE),
    pagesize=A4,
    rightMargin=0.75 * inch,
    leftMargin=0.75 * inch,
    topMargin=0.75 * inch,
    bottomMargin=0.75 * inch,
    title="Business Sales and Customer Performance Analysis Using SQL",
    author="Naseera Parveen M Y",
    subject="SQL Business Data Analysis Project"
)


# ==========================================================
# 4. COLORS
# ==========================================================

DARK_BLUE = colors.HexColor("#203864")
LIGHT_BLUE = colors.HexColor("#D9E2F3")
LIGHT_GREY = colors.HexColor("#E7E6E6")
DARK_GREY = colors.HexColor("#595959")
WHITE = colors.white
BLACK = colors.black


# ==========================================================
# 5. PARAGRAPH STYLES
# ==========================================================

styles = getSampleStyleSheet()

cover_main = ParagraphStyle(
    "CoverMain",
    fontName=BOLD,
    fontSize=17,
    leading=23,
    alignment=TA_CENTER,
    spaceAfter=15
)

cover_title = ParagraphStyle(
    "CoverTitle",
    fontName=BOLD,
    fontSize=19,
    leading=27,
    alignment=TA_CENTER,
    spaceAfter=20
)

cover_small = ParagraphStyle(
    "CoverSmall",
    fontName=FONT,
    fontSize=10,
    leading=14,
    alignment=TA_CENTER
)

cover_bold = ParagraphStyle(
    "CoverBold",
    fontName=BOLD,
    fontSize=12,
    leading=18,
    alignment=TA_CENTER
)

cover_normal = ParagraphStyle(
    "CoverNormal",
    fontName=FONT,
    fontSize=12,
    leading=19,
    alignment=TA_CENTER
)

section_heading = ParagraphStyle(
    "SectionHeading",
    fontName=BOLD,
    fontSize=14,
    leading=19,
    textColor=DARK_BLUE,
    alignment=TA_LEFT,
    spaceBefore=15,
    spaceAfter=9,
    keepWithNext=True
)

sub_heading = ParagraphStyle(
    "SubHeading",
    fontName=BOLD,
    fontSize=12,
    leading=16,
    textColor=BLACK,
    alignment=TA_LEFT,
    spaceBefore=10,
    spaceAfter=6,
    keepWithNext=True
)

body_style = ParagraphStyle(
    "BodyCustom",
    fontName=FONT,
    fontSize=11,
    leading=17,
    alignment=TA_JUSTIFY,
    spaceAfter=9
)

bullet_style = ParagraphStyle(
    "BulletCustom",
    fontName=FONT,
    fontSize=11,
    leading=16,
    alignment=TA_JUSTIFY,
    leftIndent=18,
    firstLineIndent=-10,
    spaceAfter=5
)

code_style = ParagraphStyle(
    "CodeCustom",
    fontName="Courier",
    fontSize=7.5,
    leading=11,
    alignment=TA_LEFT,
    leftIndent=8,
    rightIndent=8,
    borderPadding=8,
    backColor=colors.HexColor("#F2F2F2"),
    spaceBefore=5,
    spaceAfter=10
)

table_style = ParagraphStyle(
    "TableCustom",
    fontName=FONT,
    fontSize=8.5,
    leading=12,
    alignment=TA_LEFT
)

table_header_style = ParagraphStyle(
    "TableHeaderCustom",
    fontName=BOLD,
    fontSize=9,
    leading=12,
    alignment=TA_CENTER
)

small_note_style = ParagraphStyle(
    "SmallNote",
    fontName=ITALIC,
    fontSize=9,
    leading=13,
    alignment=TA_JUSTIFY
)


# ==========================================================
# 6. STORY
# ==========================================================

story = []


# ==========================================================
# 7. HELPER FUNCTIONS
# ==========================================================

def safe_text(value):
    return html.escape(str(value))


def add_heading(text):
    story.append(
        Paragraph(safe_text(text), section_heading)
    )


def add_subheading(text):
    story.append(
        Paragraph(safe_text(text), sub_heading)
    )


def add_paragraph(text):
    story.append(
        Paragraph(text, body_style)
    )


def add_bullet(text):
    story.append(
        Paragraph(
            "&#8226; " + safe_text(text),
            bullet_style
        )
    )


def add_code(code):

    escaped = safe_text(code)

    escaped = escaped.replace("\n", "<br/>")
    escaped = escaped.replace(" ", "&nbsp;")

    story.append(
        Paragraph(escaped, code_style)
    )


def add_table(headers, rows, widths=None):

    data = []

    header_row = [
        Paragraph(safe_text(item), table_header_style)
        for item in headers
    ]

    data.append(header_row)

    for row in rows:

        data_row = [
            Paragraph(safe_text(item), table_style)
            for item in row
        ]

        data.append(data_row)

    table = Table(
        data,
        colWidths=widths,
        repeatRows=1,
        hAlign="CENTER"
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT_GREY),
        ("TEXTCOLOR", (0, 0), (-1, 0), BLACK),
        ("GRID", (0, 0), (-1, -1), 0.5, DARK_GREY),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7)
    ]))

    story.append(table)
    story.append(Spacer(1, 12))


def add_page_number(canvas, document):

    canvas.saveState()

    page = canvas.getPageNumber()

    canvas.setFont(FONT, 9)
    canvas.setFillColor(DARK_GREY)

    canvas.drawCentredString(
        A4[0] / 2,
        0.4 * inch,
        str(page)
    )

    canvas.restoreState()


def add_csv_table(filename, title, headers=None):

    path = OUTPUT_DIR / filename

    add_subheading(title)

    if not path.exists():

        add_paragraph(
            f"The file {filename} was not found. "
            "The corresponding query results should be "
            "added after executing the SQL query."
        )

        return

    try:

        with open(
            path,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.reader(file)
            rows = list(reader)

        if not rows or len(rows) == 1:

            add_paragraph(
                f"The file {filename} currently contains "
                "only its column headings. Actual query "
                "results must be added before final submission."
            )

            return

        actual_headers = rows[0]

        if headers:
            actual_headers = headers

        actual_rows = rows[1:]

        add_table(
            actual_headers,
            actual_rows,
            None
        )

    except Exception as error:

        add_paragraph(
            f"Unable to read {filename}: {str(error)}"
        )


# ==========================================================
# 8. COVER PAGE
# ==========================================================

story.append(Spacer(1, 0.75 * inch))

story.append(
    Paragraph("PROJECT REPORT", cover_main)
)

story.append(Spacer(1, 0.55 * inch))

story.append(
    Paragraph(
        "BUSINESS SALES AND CUSTOMER<br/>"
        "PERFORMANCE ANALYSIS USING SQL",
        cover_title
    )
)

story.append(Spacer(1, 0.65 * inch))

story.append(
    Paragraph("Submitted by", cover_small)
)

story.append(Spacer(1, 0.12 * inch))

story.append(
    Paragraph(
        "<b>Naseera Parveen M Y</b>",
        cover_bold
    )
)

story.append(Spacer(1, 0.15 * inch))

story.append(
    Paragraph(
        "B.Tech - Artificial Intelligence and Data Science",
        cover_normal
    )
)

story.append(Spacer(1, 0.45 * inch))

story.append(
    Paragraph(
        "<b>PROJECT DOMAIN</b>",
        cover_bold
    )
)

story.append(
    Paragraph("Data Analysis", cover_normal)
)

story.append(Spacer(1, 0.4 * inch))

story.append(
    Paragraph(
        "<b>TOOLS AND TECHNOLOGIES</b>",
        cover_bold
    )
)

story.append(
    Paragraph(
        "MySQL | MySQL Workbench | SQL<br/>"
        "Visual Studio Code | GitHub",
        cover_normal
    )
)

story.append(Spacer(1, 0.55 * inch))

story.append(
    Paragraph(
        "<b>ACADEMIC YEAR: 2026-2027</b>",
        cover_normal
    )
)

story.append(PageBreak())


# ==========================================================
# 9. ABSTRACT
# ==========================================================

add_heading("ABSTRACT")

add_paragraph(
    "Business organisations generate large amounts of data through "
    "customer transactions, product sales and order processing. "
    "Analysing this information is important for understanding "
    "business performance, identifying customer preferences and "
    "evaluating product demand. This project, titled Business Sales "
    "and Customer Performance Analysis Using SQL, focuses on "
    "extracting meaningful information from structured business data."
)

add_paragraph(
    "The project is implemented using MySQL as the relational "
    "database management system. A database named "
    "business_sales_analysis is created with four related tables: "
    "customers, products, orders and order_items. Sample data is "
    "stored in CSV files and inserted into the corresponding "
    "database tables."
)

add_paragraph(
    "Different SQL concepts are applied to analyse the data. "
    "These include data retrieval, filtering, sorting, aggregate "
    "functions, grouping and joins. The analysis examines overall "
    "business performance, customer spending, product revenue, "
    "product quantities, category performance, monthly sales, "
    "order status and city-wise revenue."
)

add_paragraph(
    "The project demonstrates the practical application of SQL "
    "in business data analysis. The query results are organised "
    "into CSV output files and the project scripts and documentation "
    "are maintained in a GitHub repository."
)


# ==========================================================
# 10. INTRODUCTION
# ==========================================================

add_heading("1. INTRODUCTION")

add_paragraph(
    "Data has become an important resource in modern business "
    "environments. Every business activity, including customer "
    "registration, product management, sales transactions and "
    "order processing, generates data. When properly organised "
    "and analysed, this information can provide useful insights "
    "into the performance of an organisation."
)

add_paragraph(
    "Data analysis involves collecting, organising, processing "
    "and interpreting data to identify meaningful patterns and "
    "trends. In sales-related applications, data analysis can "
    "help identify high-performing products, valuable customers, "
    "popular product categories and changes in sales over time."
)

add_paragraph(
    "Structured Query Language (SQL) is widely used to manage "
    "and analyse information stored in relational databases. "
    "It allows users to retrieve records, apply conditions, "
    "perform calculations, combine tables and summarise data."
)

add_paragraph(
    "This project applies SQL to a sample business sales dataset. "
    "The data is organised into four related tables and analysed "
    "through a collection of SQL queries. MySQL Workbench is "
    "used to execute the queries, Visual Studio Code is used "
    "to maintain project files, and GitHub is used for project "
    "version control and publication."
)

add_subheading("1.1 Background of the Project")

add_paragraph(
    "Businesses need to understand both customer behaviour and "
    "sales performance to make informed decisions. Information "
    "about how much customers spend, which products generate "
    "revenue and how sales vary across locations can be useful "
    "for business planning."
)

add_paragraph(
    "A relational database provides a structured method of "
    "storing this information. By establishing relationships "
    "between customer, product and order records, SQL queries "
    "can retrieve combined information for analysis."
)

add_subheading("1.2 Problem Statement")

add_paragraph(
    "Business transaction data is distributed across different "
    "types of records, including customer details, product "
    "information, order records and individual order items. "
    "Analysing these records separately does not provide a "
    "complete picture of business performance."
)

add_paragraph(
    "The project addresses this problem by developing a "
    "relational database and using SQL queries to combine "
    "and analyse the available information. It aims to produce "
    "organised results that explain customer spending, product "
    "performance and revenue distribution."
)

add_subheading("1.3 Objectives")

for item in [
    "To understand the practical application of relational databases.",
    "To create a MySQL database for business sales analysis.",
    "To design and establish relationships between four database tables.",
    "To insert structured sample data into the database.",
    "To apply SQL data retrieval, filtering and sorting operations.",
    "To perform calculations using aggregate functions.",
    "To combine related tables using JOIN operations.",
    "To identify high-spending customers and high-performing products.",
    "To analyse revenue across product categories and customer cities.",
    "To examine monthly sales and order status distribution.",
    "To store query results and project documentation systematically."
]:
    add_bullet(item)

add_subheading("1.4 Scope of the Project")

add_paragraph(
    "The scope of this project is limited to SQL-based analysis "
    "of sample business sales data. It includes database creation, "
    "table design, data insertion, query development and result "
    "organisation. The project does not currently implement a "
    "live commercial transaction system or an automated sales "
    "forecasting application."
)

add_paragraph(
    "The analysis is intended to demonstrate how SQL can be "
    "used to retrieve and summarise structured information "
    "for basic business understanding."
)


# ==========================================================
# 11. TOOLS AND TECHNOLOGIES
# ==========================================================

add_heading("2. TOOLS AND TECHNOLOGIES")

add_paragraph(
    "The project uses database management, query execution, "
    "code editing and version control tools. Each tool has "
    "a specific role in developing and maintaining the project."
)

add_table(
    ["Technology", "Description and Purpose"],
    [
        [
            "MySQL",
            "Relational database management system used to create "
            "the database, tables and relationships."
        ],
        [
            "MySQL Workbench",
            "Graphical environment used to connect to MySQL, "
            "execute SQL queries and inspect results."
        ],
        [
            "SQL",
            "Query language used to retrieve, filter, combine "
            "and analyse business records."
        ],
        [
            "Visual Studio Code",
            "Code editor used to create and organise SQL scripts, "
            "CSV-related files and documentation."
        ],
        [
            "GitHub",
            "Online repository platform used to publish project "
            "files and maintain version history."
        ]
    ],
    [1.5 * inch, 5.0 * inch]
)

add_subheading("2.1 MySQL")

add_paragraph(
    "MySQL is a relational database management system that "
    "stores information in structured tables. It supports "
    "SQL commands for creating databases, defining tables, "
    "inserting records and retrieving information. In this "
    "project, MySQL stores all four business datasets."
)

add_subheading("2.2 MySQL Workbench")

add_paragraph(
    "MySQL Workbench provides a graphical interface for "
    "interacting with MySQL databases. It is used to establish "
    "database connections, create SQL scripts, execute queries "
    "and view query results in a result grid."
)

add_subheading("2.3 SQL")

add_paragraph(
    "SQL is the primary language used in the project. It provides "
    "commands for data definition, data manipulation and data "
    "retrieval. SQL aggregate functions and joins are particularly "
    "important for the business analysis performed in this project."
)

add_subheading("2.4 Visual Studio Code")

add_paragraph(
    "Visual Studio Code is used to maintain the project structure. "
    "Separate SQL files are created for database creation, table "
    "creation, data insertion, basic queries, aggregate queries, "
    "joins and business insights."
)

add_subheading("2.5 GitHub")

add_paragraph(
    "GitHub is used to publish the completed project repository. "
    "It provides a central location for SQL scripts, datasets, "
    "documentation and query-result files. GitHub Desktop is "
    "used to manage commits and push changes to the repository."
)


# ==========================================================
# 12. DATASET DESCRIPTION
# ==========================================================

add_heading("3. DATASET DESCRIPTION")

add_paragraph(
    "The project uses sample business data organised into four "
    "CSV files. Each CSV file represents a separate entity "
    "or transaction-related dataset. The data is inserted into "
    "the corresponding MySQL table."
)

add_table(
    ["Dataset", "Records", "Description"],
    [
        [
            "customers.csv",
            "20",
            "Customer identification and personal contact details."
        ],
        [
            "products.csv",
            "15",
            "Product names, categories, prices and stock quantities."
        ],
        [
            "orders.csv",
            "40",
            "Order identification, customer reference, date and status."
        ],
        [
            "order_items.csv",
            "60",
            "Order item identification, product reference, quantity and price."
        ]
    ],
    [1.6 * inch, 0.8 * inch, 4.1 * inch]
)

add_paragraph(
    "The four datasets contain a total of 135 sample records. "
    "The customers and products tables contain descriptive "
    "information, while orders and order_items contain "
    "transaction-related information."
)

add_subheading("3.1 Customer Dataset")

add_paragraph(
    "The customer dataset stores information about registered "
    "customers. It contains a unique customer identifier, "
    "customer name, email address, city, state and registration "
    "date. This dataset supports customer-based grouping and "
    "location-related analysis."
)

add_subheading("3.2 Product Dataset")

add_paragraph(
    "The product dataset contains details of products available "
    "in the sample business. Each product is identified by a "
    "unique product identifier. Category, price and stock "
    "quantity provide information for product-level analysis."
)

add_subheading("3.3 Orders Dataset")

add_paragraph(
    "The orders dataset records transactions made by customers. "
    "It includes order identification, customer reference, "
    "order date and order status. It establishes the relationship "
    "between customers and their orders."
)

add_subheading("3.4 Order Items Dataset")

add_paragraph(
    "The order_items dataset stores the products included in "
    "each order. It contains order item identification, order "
    "reference, product reference, quantity and unit price. "
    "It is used to calculate sales amounts and product quantities."
)


# ==========================================================
# 13. DATABASE DESIGN
# ==========================================================

add_heading("4. DATABASE DESIGN")

add_paragraph(
    "A relational database was designed to organise business "
    "information into four related tables. The database is "
    "named business_sales_analysis. Each table represents a "
    "different entity or transaction component."
)

add_code(
    "CREATE DATABASE IF NOT EXISTS business_sales_analysis;\n"
    "USE business_sales_analysis;"
)

add_subheading("4.1 Customers Table")

add_paragraph(
    "The customers table stores customer information. "
    "The customer_id column is the primary key and uniquely "
    "identifies each customer."
)

add_table(
    ["Column", "Data Type", "Purpose"],
    [
        ["customer_id", "INT", "Unique customer identifier."],
        ["customer_name", "VARCHAR(100)", "Customer name."],
        ["email", "VARCHAR(100)", "Customer email address."],
        ["city", "VARCHAR(50)", "Customer city."],
        ["state", "VARCHAR(50)", "Customer state."],
        ["registration_date", "DATE", "Customer registration date."]
    ],
    [1.7 * inch, 1.5 * inch, 3.3 * inch]
)

add_subheading("4.2 Products Table")

add_paragraph(
    "The products table stores product-related information. "
    "The product_id column acts as the primary key. The table "
    "contains product name, category, selling price and stock."
)

add_table(
    ["Column", "Data Type", "Purpose"],
    [
        ["product_id", "INT", "Unique product identifier."],
        ["product_name", "VARCHAR(100)", "Product name."],
        ["category", "VARCHAR(50)", "Product category."],
        ["price", "DECIMAL(10,2)", "Product price."],
        ["stock_quantity", "INT", "Available stock quantity."]
    ],
    [1.7 * inch, 1.5 * inch, 3.3 * inch]
)

add_subheading("4.3 Orders Table")

add_paragraph(
    "The orders table records transactions. The order_id "
    "column uniquely identifies an order. The customer_id "
    "foreign key connects the order to a customer."
)

add_table(
    ["Column", "Data Type", "Purpose"],
    [
        ["order_id", "INT", "Unique order identifier."],
        ["customer_id", "INT", "Customer reference."],
        ["order_date", "DATE", "Date of the order."],
        ["order_status", "VARCHAR(30)", "Current order status."]
    ],
    [1.7 * inch, 1.5 * inch, 3.3 * inch]
)

add_subheading("4.4 Order Items Table")

add_paragraph(
    "The order_items table records the products and quantities "
    "associated with each order. It links orders and products "
    "using foreign keys."
)

add_table(
    ["Column", "Data Type", "Purpose"],
    [
        ["order_item_id", "INT", "Unique order item identifier."],
        ["order_id", "INT", "Order reference."],
        ["product_id", "INT", "Product reference."],
        ["quantity", "INT", "Quantity of products ordered."],
        ["unit_price", "DECIMAL(10,2)", "Price per unit."]
    ],
    [1.7 * inch, 1.5 * inch, 3.3 * inch]
)


# ==========================================================
# 14. RELATIONSHIPS
# ==========================================================

add_heading("5. ENTITY RELATIONSHIPS")

add_paragraph(
    "The database uses primary and foreign keys to establish "
    "relationships between tables. These relationships allow "
    "information from different tables to be combined without "
    "storing all customer and product information repeatedly."
)

add_table(
    ["Relationship", "Key", "Explanation"],
    [
        [
            "Customers to Orders",
            "customer_id",
            "One customer can be associated with multiple orders."
        ],
        [
            "Orders to Order Items",
            "order_id",
            "One order can contain multiple order items."
        ],
        [
            "Products to Order Items",
            "product_id",
            "One product can appear in multiple order items."
        ]
    ],
    [1.8 * inch, 1.2 * inch, 3.5 * inch]
)

add_subheading("5.1 Primary Keys")

add_paragraph(
    "A primary key uniquely identifies each row in a table. "
    "The customer_id, product_id, order_id and order_item_id "
    "columns act as primary keys in their respective tables."
)

add_subheading("5.2 Foreign Keys")

add_paragraph(
    "A foreign key refers to a primary key in another table. "
    "It establishes a logical connection between related "
    "records and helps maintain referential integrity."
)

add_subheading("5.3 Importance of Relationships")

add_paragraph(
    "The relationships are essential for analysing complete "
    "transactions. For example, customer spending requires "
    "customer details from customers, order information from "
    "orders and product quantities and prices from order_items."
)


# ==========================================================
# 15. DATABASE IMPLEMENTATION
# ==========================================================

add_heading("6. DATABASE IMPLEMENTATION")

add_paragraph(
    "Database implementation involves creating the database, "
    "defining its tables and establishing the required "
    "relationships. CREATE DATABASE and CREATE TABLE statements "
    "are used for this purpose."
)

add_subheading("6.1 Database Creation")

add_code(
    "CREATE DATABASE IF NOT EXISTS business_sales_analysis;\n"
    "USE business_sales_analysis;"
)

add_subheading("6.2 Table Creation")

add_paragraph(
    "The four tables are created with suitable data types. "
    "Integer types are used for identifiers and quantities, "
    "VARCHAR is used for textual information, DATE is used "
    "for dates and DECIMAL is used for monetary values."
)

add_subheading("6.3 Data Insertion")

add_paragraph(
    "The sample records are inserted using SQL INSERT statements. "
    "The insertion process follows the foreign-key dependencies. "
    "Customer and product records are made available before "
    "their dependent order and order-item records are inserted."
)

add_subheading("6.4 Data Verification")

add_paragraph(
    "After inserting records, SELECT and COUNT queries are "
    "used to inspect the tables and verify the number of "
    "available records."
)

add_code(
    "SELECT COUNT(*) FROM customers;\n"
    "SELECT COUNT(*) FROM products;\n"
    "SELECT COUNT(*) FROM orders;\n"
    "SELECT COUNT(*) FROM order_items;"
)


# ==========================================================
# 16. SQL CONCEPTS
# ==========================================================

add_heading("7. SQL CONCEPTS USED")

add_paragraph(
    "Several SQL concepts are used to retrieve and analyse "
    "business information. These concepts provide the "
    "foundation for the analysis queries developed in the project."
)

add_table(
    ["SQL Concept", "Function", "Application"],
    [
        [
            "SELECT",
            "Retrieves data.",
            "Displays customer and product records."
        ],
        [
            "WHERE",
            "Filters records.",
            "Retrieves records matching conditions."
        ],
        [
            "ORDER BY",
            "Sorts records.",
            "Ranks customers and products."
        ],
        [
            "DISTINCT",
            "Removes duplicate values.",
            "Identifies unique categories and locations."
        ],
        [
            "LIMIT",
            "Restricts result count.",
            "Displays the top five records."
        ],
        [
            "COUNT()",
            "Counts records.",
            "Calculates order and customer counts."
        ],
        [
            "SUM()",
            "Calculates totals.",
            "Calculates revenue and quantities."
        ],
        [
            "AVG()",
            "Calculates averages.",
            "Determines average order value."
        ],
        [
            "MAX() and MIN()",
            "Find extreme values.",
            "Identifies highest and lowest values."
        ],
        [
            "GROUP BY",
            "Groups records.",
            "Calculates category and city revenue."
        ],
        [
            "JOIN",
            "Combines tables.",
            "Connects customer and order information."
        ],
        [
            "DATE_FORMAT()",
            "Formats dates.",
            "Groups orders by month."
        ]
    ],
    [1.15 * inch, 1.65 * inch, 3.7 * inch]
)

add_subheading("7.1 SELECT Statement")

add_paragraph(
    "SELECT is used to retrieve specific columns from a table. "
    "It is the most frequently used command in the project "
    "because it provides access to the stored information."
)

add_code(
    "SELECT customer_name, city\n"
    "FROM customers;"
)

add_subheading("7.2 WHERE Clause")

add_paragraph(
    "WHERE is used to retrieve only records that satisfy "
    "a particular condition. It helps narrow down the "
    "information required for a specific analysis."
)

add_code(
    "SELECT *\n"
    "FROM orders\n"
    "WHERE order_status = 'Delivered';"
)

add_subheading("7.3 ORDER BY Clause")

add_paragraph(
    "ORDER BY sorts query results in ascending or descending "
    "order. DESC is used when the highest values should appear "
    "first, while ASC is used for ascending order."
)

add_code(
    "SELECT product_name, price\n"
    "FROM products\n"
    "ORDER BY price DESC;"
)

add_subheading("7.4 Aggregate Functions")

add_paragraph(
    "Aggregate functions perform calculations over a group "
    "of records. They are useful for producing summary "
    "information from transaction data."
)

add_code(
    "SELECT COUNT(*) AS total_products,\n"
    "       AVG(price) AS average_price,\n"
    "       MAX(price) AS highest_price,\n"
    "       MIN(price) AS lowest_price\n"
    "FROM products;"
)

add_subheading("7.5 GROUP BY Clause")

add_paragraph(
    "GROUP BY combines rows having the same value in one "
    "or more columns. It is commonly used with aggregate "
    "functions to calculate category-wise or location-wise "
    "statistics."
)

add_code(
    "SELECT category, COUNT(*) AS product_count\n"
    "FROM products\n"
    "GROUP BY category;"
)

add_subheading("7.6 JOIN Operations")

add_paragraph(
    "JOIN operations retrieve related information from "
    "multiple tables. They are important in this project "
    "because customer, product and transaction information "
    "is stored separately."
)

add_code(
    "SELECT c.customer_name, o.order_date\n"
    "FROM customers c\n"
    "INNER JOIN orders o\n"
    "ON c.customer_id = o.customer_id;"
)


# ==========================================================
# 17. SQL FILE ORGANISATION
# ==========================================================

add_heading("8. SQL SCRIPT ORGANISATION")

add_paragraph(
    "The SQL scripts are separated into individual files "
    "according to their purpose. This structure makes the "
    "project easier to understand, maintain and execute."
)

add_table(
    ["SQL File", "Purpose"],
    [
        ["01_create_database.sql", "Creates and selects the database."],
        ["02_create_tables.sql", "Creates the four relational tables."],
        ["03_import_data.sql", "Contains sample data insertion statements."],
        ["04_basic_queries.sql", "Contains basic data retrieval queries."],
        ["05_aggregate_queries.sql", "Contains aggregate and grouping queries."],
        ["06_joins.sql", "Contains queries combining multiple tables."],
        ["07_business_insights.sql", "Contains business analysis queries."]
    ],
    [2.2 * inch, 4.3 * inch]
)


# ==========================================================
# 18. BUSINESS ANALYSIS
# ==========================================================

add_heading("9. DETAILED BUSINESS DATA ANALYSIS")

add_paragraph(
    "The main purpose of the project is to use SQL to "
    "analyse business performance from different perspectives. "
    "The following subsections explain the analysis performed "
    "and the business meaning of each query."
)

add_subheading("9.1 Overall Business Performance")

add_paragraph(
    "Overall business performance analysis provides a "
    "summary of the available transaction data. It calculates "
    "the number of orders, distinct customers, total units "
    "sold and total revenue."
)

add_paragraph(
    "The COUNT function is used to calculate the number "
    "of distinct orders and customers. SUM is used to "
    "calculate total quantities and revenue. A LEFT JOIN "
    "is used so that orders without matching order-item "
    "records are not excluded from the order count."
)

add_code(
    "SELECT\n"
    "COUNT(DISTINCT o.order_id) AS total_orders,\n"
    "COUNT(DISTINCT o.customer_id) AS total_customers,\n"
    "SUM(oi.quantity) AS total_units_sold,\n"
    "SUM(oi.quantity * oi.unit_price) AS total_revenue\n"
    "FROM orders o\n"
    "LEFT JOIN order_items oi\n"
    "ON o.order_id = oi.order_id;"
)

add_paragraph(
    "Business relevance: These metrics provide a basic "
    "overview of transaction volume, customer reach, "
    "product movement and sales revenue."
)

add_subheading("9.2 Customer Spending Analysis")

add_paragraph(
    "Customer spending analysis identifies the customers "
    "who contribute the highest transaction value. The "
    "customers, orders and order_items tables are joined "
    "to connect customer information with purchased items."
)

add_code(
    "SELECT\n"
    "c.customer_id,\n"
    "c.customer_name,\n"
    "c.city,\n"
    "SUM(oi.quantity * oi.unit_price) AS total_spending\n"
    "FROM customers c\n"
    "JOIN orders o\n"
    "ON c.customer_id = o.customer_id\n"
    "JOIN order_items oi\n"
    "ON o.order_id = oi.order_id\n"
    "GROUP BY c.customer_id, c.customer_name, c.city\n"
    "ORDER BY total_spending DESC\n"
    "LIMIT 5;"
)

add_paragraph(
    "Business relevance: The result helps identify high-value "
    "customers. In a real business environment, this type of "
    "analysis can support customer retention programmes "
    "and customer relationship management."
)

add_subheading("9.3 Product Revenue Analysis")

add_paragraph(
    "Product revenue analysis calculates the revenue "
    "generated by each product. The product table is joined "
    "with order_items. Revenue is calculated by multiplying "
    "the quantity sold by the unit price."
)

add_code(
    "SELECT\n"
    "p.product_id,\n"
    "p.product_name,\n"
    "SUM(oi.quantity * oi.unit_price) AS total_revenue\n"
    "FROM products p\n"
    "JOIN order_items oi\n"
    "ON p.product_id = oi.product_id\n"
    "GROUP BY p.product_id, p.product_name\n"
    "ORDER BY total_revenue DESC\n"
    "LIMIT 5;"
)

add_paragraph(
    "Business relevance: This analysis identifies products "
    "that contribute the highest revenue. It can support "
    "product performance evaluation and sales planning."
)

add_subheading("9.4 Product Quantity Analysis")

add_paragraph(
    "Product quantity analysis measures the total number "
    "of units sold for each product. Unlike revenue analysis, "
    "this query focuses on sales volume."
)

add_code(
    "SELECT\n"
    "p.product_id,\n"
    "p.product_name,\n"
    "SUM(oi.quantity) AS total_quantity_sold\n"
    "FROM products p\n"
    "JOIN order_items oi\n"
    "ON p.product_id = oi.product_id\n"
    "GROUP BY p.product_id, p.product_name\n"
    "ORDER BY total_quantity_sold DESC\n"
    "LIMIT 5;"
)

add_paragraph(
    "Business relevance: Quantity analysis helps identify "
    "products with higher sales volume. It provides a "
    "different perspective from revenue ranking because "
    "products with lower prices may sell in larger quantities."
)

add_subheading("9.5 Category-wise Revenue Analysis")

add_paragraph(
    "Category-wise revenue analysis groups products "
    "according to their category. The revenue of all "
    "order items is calculated and summarised for "
    "each category."
)

add_code(
    "SELECT\n"
    "p.category,\n"
    "SUM(oi.quantity * oi.unit_price) AS total_revenue\n"
    "FROM products p\n"
    "JOIN order_items oi\n"
    "ON p.product_id = oi.product_id\n"
    "GROUP BY p.category\n"
    "ORDER BY total_revenue DESC;"
)

add_paragraph(
    "Business relevance: Category-level analysis allows "
    "businesses to compare the revenue contribution of "
    "different product groups."
)

add_subheading("9.6 Monthly Sales Analysis")

add_paragraph(
    "Monthly sales analysis examines the distribution "
    "of orders and revenue over time. DATE_FORMAT is "
    "used to group order dates into year-month values."
)

add_code(
    "SELECT\n"
    "DATE_FORMAT(o.order_date, '%Y-%m') AS month,\n"
    "COUNT(DISTINCT o.order_id) AS total_orders,\n"
    "SUM(oi.quantity * oi.unit_price) AS total_revenue\n"
    "FROM orders o\n"
    "JOIN order_items oi\n"
    "ON o.order_id = oi.order_id\n"
    "GROUP BY DATE_FORMAT(o.order_date, '%Y-%m')\n"
    "ORDER BY month;"
)

add_paragraph(
    "Business relevance: Monthly sales analysis helps "
    "compare performance across different months and "
    "identify possible changes in order volume and revenue."
)

add_subheading("9.7 Order Status Analysis")

add_paragraph(
    "Order status analysis groups orders according to "
    "their current status. COUNT is used to calculate "
    "the number of orders in each status group."
)

add_code(
    "SELECT\n"
    "order_status,\n"
    "COUNT(*) AS total_orders\n"
    "FROM orders\n"
    "GROUP BY order_status\n"
    "ORDER BY total_orders DESC;"
)

add_paragraph(
    "Business relevance: This analysis provides an overview "
    "of order processing status. It can help identify how "
    "orders are distributed among different processing stages."
)

add_subheading("9.8 City-wise Revenue Analysis")

add_paragraph(
    "City-wise revenue analysis connects customer location "
    "information with order and order-item records. The "
    "revenue is grouped according to the city of each customer."
)

add_code(
    "SELECT\n"
    "c.city,\n"
    "SUM(oi.quantity * oi.unit_price) AS total_revenue\n"
    "FROM customers c\n"
    "JOIN orders o\n"
    "ON c.customer_id = o.customer_id\n"
    "JOIN order_items oi\n"
    "ON o.order_id = oi.order_id\n"
    "GROUP BY c.city\n"
    "ORDER BY total_revenue DESC;"
)

add_paragraph(
    "Business relevance: This query compares sales revenue "
    "across customer locations and provides a geographical "
    "view of business performance."
)

add_subheading("9.9 Average Order Value")

add_paragraph(
    "Average order value represents the average amount "
    "generated by an order. It can be calculated by "
    "dividing total revenue by the number of distinct "
    "orders containing sales items."
)

add_code(
    "SELECT\n"
    "SUM(oi.quantity * oi.unit_price) /\n"
    "COUNT(DISTINCT o.order_id) AS average_order_value\n"
    "FROM orders o\n"
    "JOIN order_items oi\n"
    "ON o.order_id = oi.order_id;"
)

add_paragraph(
    "Business relevance: Average order value provides "
    "an indication of the average transaction value "
    "within the analysed data."
)

add_subheading("9.10 Customers with Multiple Orders")

add_paragraph(
    "This analysis identifies customers who have placed "
    "more than one order. GROUP BY combines orders by "
    "customer, while HAVING filters the groups based "
    "on the number of orders."
)

add_code(
    "SELECT\n"
    "customer_id,\n"
    "COUNT(order_id) AS total_orders\n"
    "FROM orders\n"
    "GROUP BY customer_id\n"
    "HAVING COUNT(order_id) > 1;"
)

add_paragraph(
    "Business relevance: This query helps identify repeat "
    "customers and provides information about customer "
    "purchase frequency."
)


# ==========================================================
# 19. QUERY OUTPUT FILES
# ==========================================================

add_heading("10. QUERY OUTPUTS")

add_paragraph(
    "The results of the analysis are organised into "
    "CSV files inside the outputs/query_results directory. "
    "These files provide a structured way to store the "
    "results obtained from MySQL Workbench."
)

add_table(
    ["Output File", "Purpose"],
    [
        ["overall_business_performance.csv", "Overall business metrics."],
        ["top_5_customers.csv", "Highest-spending customers."],
        ["top_5_products_by_revenue.csv", "Products ranked by revenue."],
        ["top_5_products_by_quantity.csv", "Products ranked by quantity."],
        ["revenue_by_category.csv", "Revenue generated by category."],
        ["monthly_sales.csv", "Monthly order and revenue summary."],
        ["order_status_analysis.csv", "Distribution of order statuses."],
        ["city_wise_revenue.csv", "Revenue generated by customer city."]
    ],
    [3.0 * inch, 3.5 * inch]
)

add_paragraph(
    "The following tables are populated automatically from "
    "the corresponding CSV files when actual result rows "
    "are available. Header-only files are identified as "
    "incomplete instead of being presented as completed findings."
)

add_csv_table(
    "overall_business_performance.csv",
    "10.1 Overall Business Performance Results"
)

add_csv_table(
    "top_5_customers.csv",
    "10.2 Top Five Customers by Spending"
)

add_csv_table(
    "top_5_products_by_revenue.csv",
    "10.3 Top Five Products by Revenue"
)

add_csv_table(
    "top_5_products_by_quantity.csv",
    "10.4 Top Five Products by Quantity"
)

add_csv_table(
    "revenue_by_category.csv",
    "10.5 Revenue by Category"
)

add_csv_table(
    "monthly_sales.csv",
    "10.6 Monthly Sales Results"
)

add_csv_table(
    "order_status_analysis.csv",
    "10.7 Order Status Results"
)

add_csv_table(
    "city_wise_revenue.csv",
    "10.8 City-wise Revenue Results"
)


# ==========================================================
# 20. RESULTS AND DISCUSSION
# ==========================================================

add_heading("11. RESULTS AND DISCUSSION")

add_paragraph(
    "The project demonstrates how relational business data "
    "can be analysed using SQL. The database structure "
    "allows customer, product and order information to "
    "be combined through relationships and joins."
)

add_paragraph(
    "Basic SQL queries provide access to individual "
    "records, while aggregate queries summarise information "
    "across multiple rows. JOIN operations make it possible "
    "to calculate customer spending and product revenue "
    "using data stored in separate tables."
)

add_paragraph(
    "The analysis is organised into eight output categories. "
    "These categories cover overall business performance, "
    "customer spending, product revenue, product quantities, "
    "category revenue, monthly sales, order status and "
    "city-wise revenue."
)

add_paragraph(
    "The output CSV files can also be used in future "
    "visualisation projects. For example, category revenue "
    "can be represented using a bar chart, while monthly "
    "revenue can be represented using a line chart."
)


# ==========================================================
# 21. BUSINESS INSIGHTS
# ==========================================================

add_heading("12. BUSINESS INSIGHTS")

add_paragraph(
    "Business insights are conclusions drawn from the "
    "results of data analysis. The SQL queries in this "
    "project are designed to provide information from "
    "different business perspectives."
)

add_subheading("12.1 Customer Insights")

add_paragraph(
    "Customer spending analysis helps compare the "
    "transaction value associated with different "
    "customers. Identifying repeat customers can also "
    "provide information about purchasing frequency."
)

add_subheading("12.2 Product Insights")

add_paragraph(
    "Product revenue and quantity analysis measure "
    "product performance in two different ways. "
    "Revenue indicates financial contribution, while "
    "quantity indicates the number of units sold."
)

add_subheading("12.3 Category Insights")

add_paragraph(
    "Category-wise revenue provides a comparison of "
    "sales contributions across product categories. "
    "It can support the evaluation of product group "
    "performance."
)

add_subheading("12.4 Time-based Insights")

add_paragraph(
    "Monthly sales analysis provides a time-based "
    "view of order activity and revenue. Comparing "
    "monthly results can help identify variations "
    "in sales performance."
)

add_subheading("12.5 Location-based Insights")

add_paragraph(
    "City-wise revenue provides information about "
    "the geographical distribution of sales. It "
    "allows comparisons between locations represented "
    "in the customer dataset."
)

add_subheading("12.6 Operational Insights")

add_paragraph(
    "Order status analysis summarises the distribution "
    "of orders across different statuses. It can help "
    "describe the order-processing situation represented "
    "by the sample dataset."
)


# ==========================================================
# 22. PROJECT STRUCTURE
# ==========================================================

add_heading("13. PROJECT FOLDER STRUCTURE")

add_paragraph(
    "The project is organised into separate directories "
    "to maintain a clear distinction between raw data, "
    "SQL scripts, documentation and query outputs."
)

add_code(
    "Business-Sales-SQL-Analysis/\n"
    "|\n"
    "|-- data/\n"
    "|   |-- raw/\n"
    "|   |-- processed/\n"
    "|\n"
    "|-- documentation/\n"
    "|   |-- business_insights.md\n"
    "|\n"
    "|-- outputs/\n"
    "|   |-- query_results/\n"
    "|\n"
    "|-- sql/\n"
    "|   |-- 01_create_database.sql\n"
    "|   |-- 02_create_tables.sql\n"
    "|   |-- 03_import_data.sql\n"
    "|   |-- 04_basic_queries.sql\n"
    "|   |-- 05_aggregate_queries.sql\n"
    "|   |-- 06_joins.sql\n"
    "|   |-- 07_business_insights.sql\n"
    "|\n"
    "|-- report/\n"
    "|   |-- generate_report.py\n"
    "|\n"
    "|-- README.md\n"
    "|-- requirements.txt\n"
    "|-- .gitignore"
)

add_paragraph(
    "The data directory stores the CSV datasets. The SQL "
    "directory stores database and analysis scripts. The "
    "documentation directory contains written project "
    "information, while outputs/query_results stores "
    "the exported analysis results. The report directory "
    "contains the PDF report and its generation script."
)


# ==========================================================
# 23. LIMITATIONS
# ==========================================================

add_heading("14. LIMITATIONS")

add_paragraph(
    "The project is based on a limited sample dataset. "
    "Therefore, its results represent only the records "
    "available in the sample business database."
)

for item in [
    "The dataset contains a limited number of customers, products and orders.",
    "The project does not connect to a live business transaction system.",
    "The analysis is descriptive and does not predict future sales.",
    "The quality of the findings depends on the accuracy and completeness of the sample data.",
    "The project does not currently include an interactive business intelligence dashboard."
]:
    add_bullet(item)


# ==========================================================
# 24. FUTURE ENHANCEMENTS
# ==========================================================

add_heading("15. FUTURE ENHANCEMENTS")

add_paragraph(
    "The project can be extended with additional technologies "
    "and analytical methods to provide more comprehensive "
    "business analysis."
)

add_subheading("15.1 Interactive Dashboard")

add_paragraph(
    "The SQL query outputs can be connected to Power BI "
    "or Tableau to create interactive dashboards. Charts, "
    "filters and summary cards can help users explore "
    "sales information visually."
)

add_subheading("15.2 Python Integration")

add_paragraph(
    "Python libraries such as Pandas and Matplotlib can "
    "be used to perform further data processing and "
    "visualisation. Python can also automate the process "
    "of generating reports from query outputs."
)

add_subheading("15.3 Larger Datasets")

add_paragraph(
    "The database can be extended with larger datasets "
    "containing additional customers, products and "
    "transactions. This would provide a broader basis "
    "for business analysis."
)

add_subheading("15.4 Sales Forecasting")

add_paragraph(
    "Historical sales information can be used in future "
    "projects to explore forecasting techniques. "
    "Machine learning models may be developed to "
    "estimate future sales trends after suitable "
    "data preparation and validation."
)


# ==========================================================
# 25. CONCLUSION
# ==========================================================

add_heading("16. CONCLUSION")

add_paragraph(
    "The Business Sales and Customer Performance Analysis "
    "Using SQL project demonstrates the practical use of "
    "relational databases and SQL queries for business "
    "data analysis. The project begins with the creation "
    "of a MySQL database and the design of four related "
    "tables representing customers, products, orders "
    "and order items."
)

add_paragraph(
    "The sample datasets are inserted into the database "
    "and analysed using different SQL operations. "
    "SELECT, WHERE, ORDER BY, aggregate functions, "
    "GROUP BY and JOIN operations are applied to "
    "retrieve and summarise business information."
)

add_paragraph(
    "The analysis covers overall business performance, "
    "customer spending, product revenue, product "
    "quantity, category-wise revenue, monthly sales, "
    "order status and city-wise revenue. The resulting "
    "information is organised into CSV output files."
)

add_paragraph(
    "Through this project, practical experience is "
    "gained in relational database design, SQL query "
    "development, data organisation and business "
    "analysis. The project also establishes a foundation "
    "for future work involving data visualisation, "
    "business intelligence and predictive analytics."
)


# ==========================================================
# 26. REFERENCES
# ==========================================================

add_heading("17. REFERENCES")

references = [
    "MySQL Official Documentation - https://dev.mysql.com/doc/",
    "MySQL Workbench Documentation - https://dev.mysql.com/doc/workbench/en/",
    "W3Schools SQL Tutorial - https://www.w3schools.com/sql/",
    "Microsoft Visual Studio Code Documentation - https://code.visualstudio.com/docs",
    "GitHub Documentation - https://docs.github.com/",
    "ReportLab Documentation - https://docs.reportlab.com/"
]

for reference in references:
    add_bullet(reference)


# ==========================================================
# 27. GENERATE PDF
# ==========================================================

doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)

print("\n" + "=" * 55)
print("PROJECT REPORT GENERATED SUCCESSFULLY")
print("=" * 55)
print(f"File: {PDF_FILE}")
print("Format: PDF")
print("Page size: A4")
print("Font: Times New Roman (if installed)")
print("Layout: Professional academic report")
print("=" * 55)
