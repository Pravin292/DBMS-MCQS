import streamlit as st
import random
import copy

# ─────────────────────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="DBMS MCQs – Master Database Concepts",
    page_icon="🗄️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────
# Custom CSS – Royal Grey & Gold Premium Theme
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;500;600;700;800;900&family=Inter:wght@300;400;500;600;700&display=swap');

/* ── Global ───────────────────────────────────── */
html, body, [class*="st-"] {
    font-family: 'Inter', sans-serif;
}
.stApp {
    background: linear-gradient(160deg, #1a1a1a 0%, #2a2a2a 30%, #1e1e1e 60%, #252525 100%);
    color: #e8e0d4;
}

/* hide default header */
header[data-testid="stHeader"] {
    background: transparent !important;
}

/* ── Sidebar ──────────────────────────────────── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a1a 0%, #222222 50%, #1a1a1a 100%) !important;
    border-right: 1px solid rgba(212, 175, 55, 0.2);
}
section[data-testid="stSidebar"] .stMarkdown h1,
section[data-testid="stSidebar"] .stMarkdown h2,
section[data-testid="stSidebar"] .stMarkdown h3 {
    color: #d4af37 !important;
    font-family: 'Playfair Display', serif !important;
}

/* ── Hero Header ──────────────────────────────── */
.hero-header {
    background: linear-gradient(135deg, rgba(212, 175, 55, 0.12) 0%, rgba(184, 134, 11, 0.08) 50%, rgba(212, 175, 55, 0.12) 100%);
    border: 1px solid rgba(212, 175, 55, 0.35);
    border-radius: 20px;
    padding: 2.5rem 2rem;
    margin-bottom: 2rem;
    text-align: center;
    position: relative;
    overflow: hidden;
    animation: fadeInDown 0.7s ease;
}
.hero-header::before {
    content: '';
    position: absolute;
    top: 0; left: -100%;
    width: 200%; height: 100%;
    background: linear-gradient(90deg, transparent, rgba(212,175,55,0.06), transparent);
    animation: goldShine 4s ease infinite;
}
.hero-header h1 {
    font-family: 'Playfair Display', serif;
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(135deg, #d4af37 0%, #f5d76e 30%, #d4af37 60%, #b8860b 100%);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 3s linear infinite;
    margin: 0;
    position: relative;
    z-index: 1;
}
.hero-header p {
    color: #a09888;
    font-size: 1.05rem;
    margin-top: 0.5rem;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    font-weight: 400;
    position: relative;
    z-index: 1;
}
@keyframes shimmer { to { background-position: 200% center; } }
@keyframes goldShine { 0% { left: -100%; } 100% { left: 100%; } }
@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-20px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(14px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* ── Glass Card (question) ────────────────────── */
.glass-card {
    background: linear-gradient(135deg, rgba(42,42,42,0.9) 0%, rgba(35,35,35,0.95) 100%);
    border: 1px solid rgba(212, 175, 55, 0.2);
    border-radius: 16px;
    padding: 1.8rem 2rem;
    margin-bottom: 0.8rem;
    transition: all 0.3s ease;
    animation: fadeIn 0.5s ease;
    box-shadow: 0 4px 20px rgba(0,0,0,0.25);
}
.glass-card:hover {
    border-color: rgba(212, 175, 55, 0.4);
    box-shadow: 0 6px 30px rgba(212,175,55,0.08), 0 4px 20px rgba(0,0,0,0.3);
}

/* ── Question styling ─────────────────────────── */
.q-number {
    display: inline-block;
    background: linear-gradient(135deg, #d4af37, #b8860b);
    color: #1a1a1a;
    font-weight: 800;
    border-radius: 10px;
    padding: 5px 16px;
    font-size: 0.9rem;
    letter-spacing: 0.5px;
}
.q-category {
    display: inline-block;
    background: rgba(212,175,55,0.1);
    color: #d4af37;
    font-size: 0.78rem;
    border-radius: 20px;
    padding: 4px 14px;
    margin-left: 10px;
    font-weight: 500;
    border: 1px solid rgba(212,175,55,0.15);
    letter-spacing: 0.5px;
}
.q-text {
    font-family: 'Playfair Display', serif;
    font-size: 1.25rem;
    font-weight: 600;
    color: #f0ece4;
    margin: 0.8rem 0 0 0;
    line-height: 1.6;
}

/* ── Option Buttons ───────────────────────────── */
.option-btn {
    display: block;
    width: 100%;
    text-align: left;
    padding: 1rem 1.4rem;
    margin: 0.45rem 0;
    border-radius: 12px;
    border: 1.5px solid rgba(212,175,55,0.15);
    background: linear-gradient(135deg, rgba(45,45,45,0.95) 0%, rgba(38,38,38,0.95) 100%);
    color: #e0d8cc;
    font-size: 1.05rem;
    font-weight: 500;
    cursor: pointer;
    transition: all 0.3s ease;
    font-family: 'Inter', sans-serif;
    letter-spacing: 0.3px;
    line-height: 1.5;
}
.option-btn:hover {
    border-color: rgba(212,175,55,0.6);
    background: linear-gradient(135deg, rgba(212,175,55,0.12) 0%, rgba(184,134,11,0.08) 100%);
    color: #f5d76e;
    transform: translateX(6px);
    box-shadow: 0 4px 16px rgba(212,175,55,0.1);
}
.option-btn .letter {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 32px;
    height: 32px;
    border-radius: 8px;
    background: rgba(212,175,55,0.12);
    color: #d4af37;
    font-weight: 700;
    font-size: 0.9rem;
    margin-right: 14px;
    border: 1px solid rgba(212,175,55,0.2);
    flex-shrink: 0;
}

/* ── Correct option ───────────────────────────── */
.option-correct {
    border-color: rgba(46, 204, 113, 0.6) !important;
    background: linear-gradient(135deg, rgba(46,204,113,0.15) 0%, rgba(39,174,96,0.08) 100%) !important;
    color: #6ef5a5 !important;
    box-shadow: 0 0 20px rgba(46,204,113,0.1);
}
.option-correct .letter {
    background: rgba(46,204,113,0.25) !important;
    color: #2ecc71 !important;
    border-color: rgba(46,204,113,0.4) !important;
}

/* ── Wrong option ─────────────────────────────── */
.option-wrong {
    border-color: rgba(231, 76, 60, 0.5) !important;
    background: linear-gradient(135deg, rgba(231,76,60,0.15) 0%, rgba(192,57,43,0.08) 100%) !important;
    color: #f5a5a5 !important;
    box-shadow: 0 0 20px rgba(231,76,60,0.08);
}
.option-wrong .letter {
    background: rgba(231,76,60,0.25) !important;
    color: #e74c3c !important;
    border-color: rgba(231,76,60,0.4) !important;
}

/* ── Dimmed option ────────────────────────────── */
.option-dim {
    opacity: 0.45;
    pointer-events: none;
}

/* ── Feedback boxes ───────────────────────────── */
.correct-box {
    background: linear-gradient(135deg, rgba(46, 204, 113, 0.1) 0%, rgba(39, 174, 96, 0.06) 100%);
    border: 1px solid rgba(46, 204, 113, 0.35);
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin: 1rem 0 0.5rem 0;
    animation: fadeIn 0.4s ease;
}
.correct-box .fb-title {
    color: #2ecc71;
    font-weight: 700;
    font-size: 1.1rem;
    font-family: 'Playfair Display', serif;
}
.correct-box .fb-explain {
    color: #a8e6c3;
    font-size: 0.95rem;
    margin-top: 0.6rem;
    line-height: 1.7;
}

.wrong-box {
    background: linear-gradient(135deg, rgba(231, 76, 60, 0.1) 0%, rgba(192, 57, 43, 0.06) 100%);
    border: 1px solid rgba(231, 76, 60, 0.3);
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin: 1rem 0 0.5rem 0;
    animation: fadeIn 0.4s ease;
}
.wrong-box .fb-title {
    color: #e74c3c;
    font-weight: 700;
    font-size: 1.1rem;
    font-family: 'Playfair Display', serif;
}
.wrong-box .fb-explain {
    color: #f5b8b8;
    font-size: 0.95rem;
    margin-top: 0.6rem;
    line-height: 1.7;
}

/* ── Progress bar ─────────────────────────────── */
.progress-container {
    background: rgba(35, 35, 35, 0.8);
    border-radius: 14px;
    padding: 1.1rem 1.4rem;
    border: 1px solid rgba(212,175,55,0.15);
    margin-bottom: 1.8rem;
    box-shadow: 0 2px 12px rgba(0,0,0,0.2);
}
.progress-bar-track {
    background: rgba(255,255,255,0.06);
    border-radius: 8px;
    height: 10px;
    overflow: hidden;
    margin-top: 0.6rem;
}
.progress-bar-fill {
    height: 100%;
    border-radius: 8px;
    background: linear-gradient(90deg, #b8860b, #d4af37, #f5d76e);
    transition: width 0.6s ease;
    box-shadow: 0 0 8px rgba(212,175,55,0.4);
}
.score-text {
    color: #c9b97b;
    font-weight: 600;
    font-size: 0.92rem;
    letter-spacing: 0.5px;
}

/* ── Category header ──────────────────────────── */
.cat-header {
    font-family: 'Playfair Display', serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: #d4af37;
    padding: 1.2rem 0 0.6rem 0;
    margin-top: 1rem;
    border-bottom: 1px solid rgba(212,175,55,0.15);
    margin-bottom: 1.2rem;
}

/* ── Divider ──────────────────────────────────── */
.q-divider {
    border: none;
    border-top: 1px solid rgba(212,175,55,0.08);
    margin: 1.5rem 0 1.8rem 0;
}

/* ── Watermark ────────────────────────────────── */
.watermark {
    position: fixed;
    bottom: 16px;
    right: 22px;
    color: rgba(212, 175, 55, 0.5);
    font-size: 0.82rem;
    font-weight: 600;
    letter-spacing: 1px;
    z-index: 9999;
    pointer-events: none;
    font-family: 'Playfair Display', serif;
    text-shadow: 0 0 12px rgba(212,175,55,0.2);
}

/* ── Streamlit radio – HIDE default ───────────── */
.stRadio { display: none !important; }

/* ── Streamlit button overrides ───────────────── */
div.stButton > button {
    background: linear-gradient(135deg, #d4af37, #b8860b) !important;
    color: #1a1a1a !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.55rem 1.6rem !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 16px rgba(212,175,55,0.25) !important;
    letter-spacing: 0.5px !important;
    font-family: 'Inter', sans-serif !important;
}
div.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 24px rgba(212,175,55,0.4) !important;
    background: linear-gradient(135deg, #f5d76e, #d4af37) !important;
}

/* ── Metric cards ─────────────────────────────── */
div[data-testid="stMetric"] {
    background: rgba(35, 35, 35, 0.8);
    border: 1px solid rgba(212,175,55,0.12);
    border-radius: 12px;
    padding: 0.8rem;
}
div[data-testid="stMetric"] label {
    color: #a09888 !important;
}
div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
    color: #d4af37 !important;
    font-family: 'Playfair Display', serif !important;
}

/* ── Completion card ──────────────────────────── */
.completion-card {
    background: linear-gradient(135deg, rgba(212,175,55,0.1) 0%, rgba(42,42,42,0.9) 50%, rgba(212,175,55,0.1) 100%);
    border: 1.5px solid rgba(212,175,55,0.4);
    border-radius: 20px;
    padding: 2.5rem 2rem;
    text-align: center;
    margin: 1rem 0 2rem 0;
    animation: fadeIn 0.6s ease;
    box-shadow: 0 8px 30px rgba(212,175,55,0.08);
}
.completion-card .emoji { font-size: 3.5rem; }
.completion-card .score-big {
    font-family: 'Playfair Display', serif;
    font-size: 1.6rem;
    font-weight: 800;
    color: #d4af37;
    margin: 0.6rem 0;
}
.completion-card .msg {
    color: #a09888;
    font-size: 1.05rem;
}
</style>

<!-- Watermark -->
<div class="watermark">Made by Pravin Naidu ✦</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# Question Data
# ─────────────────────────────────────────────────────────────

SET1_QUESTIONS = [
    {"q": "What is data?", "options": ["Processed information", "Raw facts and figures", "Organized knowledge", "Stored information"], "answer": "B", "category": "Basics of Data", "explanation": "Data refers to raw, unprocessed facts and figures that, by themselves, have no particular meaning. It is only when data is processed and organized that it becomes useful information."},
    {"q": "When data is processed and organized it becomes:", "options": ["File", "Database", "Information", "Table"], "answer": "C", "category": "Basics of Data", "explanation": "When raw data is processed, organized, and given context, it becomes information — meaningful and useful for decision-making."},
    {"q": "Which of the following is an example of raw data?", "options": ["Student report card", "Student marks like 85, 92, 78", "Final grade", "Average score"], "answer": "B", "category": "Basics of Data", "explanation": "Raw data consists of individual, unprocessed values like 85, 92, 78. A report card, final grade, or average score are all processed/derived from raw data."},
    {"q": "Structured data is data that:", "options": ["Has no format", "Is organized in rows and columns", "Is stored randomly", "Cannot be stored"], "answer": "B", "category": "Basics of Data", "explanation": "Structured data is highly organized and formatted so it is easily searchable in relational databases — stored in rows (records) and columns (attributes)."},
    {"q": "Unstructured data refers to:", "options": ["Data with fixed format", "Data stored in tables", "Data without a fixed structure", "Numerical data only"], "answer": "C", "category": "Basics of Data", "explanation": "Unstructured data lacks a predefined format or organization — examples include emails, videos, images, and social media posts."},
    {"q": "A traditional file system stores data in:", "options": ["Tables", "Separate files", "Databases", "Servers"], "answer": "B", "category": "Traditional File System", "explanation": "Traditional file systems store data in individual, separate files on disk. Each application maintains its own files, leading to data redundancy and inconsistency."},
    {"q": "Which is an example of a file used in traditional systems?", "options": ["Student.docx", "Fees.csv", "Attendance.xlsx", "All of the above"], "answer": "D", "category": "Traditional File System", "explanation": "All of these (.docx, .csv, .xlsx) are individual files used in traditional file-based systems — each storing data independently."},
    {"q": "Storing the same data in multiple files is called:", "options": ["Data isolation", "Data redundancy", "Data security", "Data sharing"], "answer": "B", "category": "Traditional File System", "explanation": "Data redundancy occurs when the same piece of data is stored in multiple places. This wastes storage and creates maintenance problems."},
    {"q": "If data changes in one file but not others it causes:", "options": ["Data redundancy", "Data inconsistency", "Data security", "Data compression"], "answer": "B", "category": "Traditional File System", "explanation": "Data inconsistency arises when duplicate copies of data are not updated uniformly — different files show different values for the same data."},
    {"q": "Difficulty in finding information in many files is called:", "options": ["Data access problem", "Data storage problem", "Data compression", "Data recovery"], "answer": "A", "category": "Traditional File System", "explanation": "When data is scattered across many files with no centralized system to query, users face data access problems — retrieving specific information becomes slow and difficult."},
    {"q": "A database is:", "options": ["Collection of programs", "Organized collection of related data", "Random data storage", "A text file"], "answer": "B", "category": "Database Concept", "explanation": "A database is a structured, organized collection of related data that can be easily accessed, managed, and updated."},
    {"q": "A database allows users to:", "options": ["Store data", "Retrieve data", "Update data", "All of the above"], "answer": "D", "category": "Database Concept", "explanation": "Databases provide comprehensive data management — users can store, retrieve, update, and delete data efficiently through the DBMS."},
    {"q": "Which is an example of a database?", "options": ["College database", "Hospital database", "Bank database", "All of the above"], "answer": "D", "category": "Database Concept", "explanation": "Databases are used across all domains — colleges track students, hospitals track patients, banks track accounts. All are real-world database examples."},
    {"q": "DBMS stands for:", "options": ["Data Backup Management System", "Database Management System", "Database Mapping System", "Data Memory System"], "answer": "B", "category": "DBMS", "explanation": "DBMS stands for Database Management System — software that manages the creation, maintenance, and use of databases."},
    {"q": "DBMS helps to:", "options": ["Store data", "Manage data", "Retrieve data", "All of the above"], "answer": "D", "category": "DBMS", "explanation": "A DBMS provides a comprehensive environment for storing, organizing, managing, and retrieving data efficiently and securely."},
    {"q": "Which is an advantage of DBMS?", "options": ["Data security", "Organized storage", "Easy data access", "All of the above"], "answer": "D", "category": "DBMS", "explanation": "DBMS provides multiple advantages including data security (access control), organized storage (structured tables), and easy data access (SQL queries)."},
    {"q": "DBMS improves:", "options": ["Data redundancy", "Data inconsistency", "Data security", "Data duplication"], "answer": "C", "category": "DBMS", "explanation": "DBMS improves data security through access control, authentication, and authorization mechanisms. It reduces (not improves) redundancy and inconsistency."},
    {"q": "DBMS stores data in:", "options": ["Files", "Tables", "Documents", "Images"], "answer": "B", "category": "DBMS", "explanation": "A relational DBMS stores data in tables (relations), where each table consists of rows (records/tuples) and columns (attributes/fields)."},
    {"q": "Which is a type of DBMS model?", "options": ["Hierarchical", "Network", "Relational", "All of the above"], "answer": "D", "category": "Types of DBMS", "explanation": "The three main DBMS models are Hierarchical (tree structure), Network (graph structure), and Relational (table structure). All are valid DBMS types."},
    {"q": "The most widely used DBMS model is:", "options": ["Network", "Hierarchical", "Relational", "Object"], "answer": "C", "category": "Types of DBMS", "explanation": "The Relational model (RDBMS) is the most popular due to its simplicity, flexibility, and support for SQL. Examples: MySQL, PostgreSQL, Oracle."},
    {"q": "SQL stands for:", "options": ["Structured Query Language", "System Query Language", "Server Query Language", "Standard Question Language"], "answer": "A", "category": "SQL", "explanation": "SQL stands for Structured Query Language — the standard language for managing and manipulating relational databases."},
    {"q": "SQL is used to:", "options": ["Create databases", "Manage data", "Retrieve data", "All of the above"], "answer": "D", "category": "SQL", "explanation": "SQL is a versatile language used to create, read, update, and delete (CRUD) data in databases, as well as manage database structure and access."},
    {"q": "SQL commands are divided into:", "options": ["DDL", "DML", "DQL", "All of the above"], "answer": "D", "category": "SQL Commands", "explanation": "SQL commands are categorized into DDL (structure), DML (data manipulation), DQL (queries), DCL (access control), and TCL (transactions)."},
    {"q": "DDL stands for:", "options": ["Data Definition Language", "Data Development Language", "Data Design Language", "Data Database Language"], "answer": "A", "category": "DDL", "explanation": "DDL stands for Data Definition Language — commands that define and modify the structure (schema) of database objects like tables, indexes, and views."},
    {"q": "DDL commands are used to:", "options": ["Define database structure", "Insert data", "Delete data", "Retrieve data"], "answer": "A", "category": "DDL", "explanation": "DDL commands (CREATE, ALTER, DROP, TRUNCATE) define and modify the structure of database objects — they do not deal with the actual data inside tables."},
    {"q": "Which is a DDL command?", "options": ["CREATE", "INSERT", "SELECT", "UPDATE"], "answer": "A", "category": "DDL", "explanation": "CREATE is a DDL command used to create new database objects (tables, views, indexes). INSERT is DML, SELECT is DQL, UPDATE is DML."},
    {"q": "Which command deletes a table structure?", "options": ["INSERT", "DROP", "UPDATE", "SELECT"], "answer": "B", "category": "DDL", "explanation": "DROP removes the entire table including its structure and all data permanently. Unlike DELETE (which removes rows), DROP removes the table itself."},
    {"q": "Which command changes table structure?", "options": ["ALTER", "SELECT", "DELETE", "INSERT"], "answer": "A", "category": "DDL", "explanation": "ALTER is a DDL command that modifies the structure of an existing table — adding/dropping columns, changing data types, adding constraints, etc."},
    {"q": "DML stands for:", "options": ["Data Manipulation Language", "Data Management Language", "Data Memory Language", "Data Model Language"], "answer": "A", "category": "DML", "explanation": "DML stands for Data Manipulation Language — commands used to manipulate (insert, update, delete) the actual data stored in database tables."},
    {"q": "DML commands are used to:", "options": ["Modify data", "Insert data", "Delete data", "All of the above"], "answer": "D", "category": "DML", "explanation": "DML commands (INSERT, UPDATE, DELETE) are used to manipulate data within tables — inserting new records, modifying existing ones, and removing records."},
    {"q": "Which command inserts new data?", "options": ["INSERT", "DELETE", "SELECT", "ALTER"], "answer": "A", "category": "DML", "explanation": "INSERT is the DML command used to add new rows/records into a database table. Syntax: INSERT INTO table_name VALUES (...)."},
    {"q": "Which command removes records from a table?", "options": ["INSERT", "DELETE", "CREATE", "SELECT"], "answer": "B", "category": "DML", "explanation": "DELETE is the DML command that removes specific rows from a table based on a condition (WHERE clause). The table structure remains intact."},
    {"q": "Which command modifies existing data?", "options": ["UPDATE", "CREATE", "DROP", "SELECT"], "answer": "A", "category": "DML", "explanation": "UPDATE is the DML command used to modify existing records in a table. Syntax: UPDATE table SET column=value WHERE condition."},
    {"q": "DQL stands for:", "options": ["Data Query Language", "Data Question Language", "Data Quick Language", "Data Queue Language"], "answer": "A", "category": "DQL", "explanation": "DQL stands for Data Query Language — it contains the SELECT command used specifically for querying and retrieving data from databases."},
    {"q": "Which command retrieves data from a database?", "options": ["INSERT", "SELECT", "UPDATE", "DELETE"], "answer": "B", "category": "DQL", "explanation": "SELECT is the DQL command that retrieves data from one or more tables. It is the most frequently used SQL command."},
    {"q": "DBMS helps reduce:", "options": ["Data redundancy", "Data access", "Data security", "Data storage"], "answer": "A", "category": "DBMS Concepts", "explanation": "One of the primary benefits of DBMS is reducing data redundancy through normalization and centralized data management."},
    {"q": "Which problem occurs when same data is stored multiple times?", "options": ["Data isolation", "Data redundancy", "Data access", "Data sharing"], "answer": "B", "category": "DBMS Concepts", "explanation": "Data redundancy is the unnecessary duplication of data across storage locations, leading to wasted space and potential inconsistency."},
    {"q": "Poor security in traditional file system means:", "options": ["Data easily modified by anyone", "Data protected strongly", "Data encrypted", "Data stored safely"], "answer": "A", "category": "DBMS Concepts", "explanation": "Traditional file systems lack built-in access control, meaning any user with file access can modify the data — posing significant security risks."},
    {"q": "Data stored in different formats causes:", "options": ["Data redundancy", "Data isolation", "Data security", "Data backup"], "answer": "B", "category": "DBMS Concepts", "explanation": "Data isolation occurs when data is scattered in different files with different formats, making it difficult to access and integrate related information."},
    {"q": "DBMS improves:", "options": ["Data organization", "Data access speed", "Data security", "All of the above"], "answer": "D", "category": "DBMS Concepts", "explanation": "DBMS provides comprehensive improvements: organized storage (tables/schemas), fast access (indexes/queries), and security (access control/authentication)."},
    {"q": "SQL is mainly used for:", "options": ["Data analysis", "Database management", "Programming", "Networking"], "answer": "B", "category": "Mixed", "explanation": "SQL's primary purpose is database management — creating, querying, updating, and managing relational databases."},
    {"q": "Which SQL command creates a table?", "options": ["CREATE", "INSERT", "SELECT", "DELETE"], "answer": "A", "category": "Mixed", "explanation": "CREATE TABLE is the DDL command used to create a new table in a database, defining its columns, data types, and constraints."},
    {"q": "Which command removes a table completely?", "options": ["DELETE", "DROP", "UPDATE", "SELECT"], "answer": "B", "category": "Mixed", "explanation": "DROP TABLE removes the entire table — both its structure and all data — from the database permanently. DELETE only removes rows."},
    {"q": "Which command adds new records to a table?", "options": ["UPDATE", "INSERT", "SELECT", "DROP"], "answer": "B", "category": "Mixed", "explanation": "INSERT INTO is used to add new rows of data into an existing table. It's a DML command."},
    {"q": "Which command changes existing data?", "options": ["UPDATE", "CREATE", "INSERT", "SELECT"], "answer": "A", "category": "Mixed", "explanation": "UPDATE modifies existing records in a table. You specify which rows to change using a WHERE clause and set new values."},
    {"q": "Which command displays data?", "options": ["SELECT", "INSERT", "UPDATE", "DROP"], "answer": "A", "category": "Mixed", "explanation": "SELECT is the command used to query and display data from one or more tables. It's the foundation of all database queries."},
    {"q": "DBMS mainly stores data in:", "options": ["Files", "Tables", "Documents", "Images"], "answer": "B", "category": "Mixed", "explanation": "Relational DBMS stores data in tables (relations). Each table has rows (tuples/records) and columns (attributes/fields)."},
    {"q": "A database improves:", "options": ["Data management", "Data access", "Data security", "All of the above"], "answer": "D", "category": "Mixed", "explanation": "Databases provide holistic improvements to data management, enabling efficient access, robust security, and systematic organization of information."},
    {"q": "Example of database application:", "options": ["Banking system", "Hospital management", "Library system", "All of the above"], "answer": "D", "category": "Mixed", "explanation": "Databases power virtually every modern application — banking (transactions), hospitals (patient records), libraries (catalog management), and many more."},
    {"q": "The main purpose of DBMS is:", "options": ["Store data efficiently", "Manage data", "Retrieve data easily", "All of the above"], "answer": "D", "category": "Mixed", "explanation": "DBMS serves as a complete data management solution — efficiently storing, systematically managing, and easily retrieving data as needed."},
]

SET2_QUESTIONS = [
    {"q": "A key used to uniquely identify a record in a table is called:", "options": ["Attribute", "Key constraint", "Entity", "Relation"], "answer": "B", "category": "Key Constraints", "explanation": "A key constraint is a rule that uses one or more columns to uniquely identify each record in a table, ensuring data integrity."},
    {"q": "Which key uniquely identifies a row in a table?", "options": ["Primary Key", "Foreign Key", "Composite Key", "Super Key"], "answer": "A", "category": "Key Constraints", "explanation": "A Primary Key is the chosen unique identifier for each row in a table. It must be unique and cannot contain NULL values."},
    {"q": "A Super Key is:", "options": ["A minimal key", "A set of attributes that uniquely identifies a record", "Always two attributes", "A foreign key"], "answer": "B", "category": "Key Constraints", "explanation": "A Super Key is any set of one or more attributes that can uniquely identify a record. It may contain extra (non-essential) attributes."},
    {"q": "A Candidate Key is:", "options": ["A super key with no extra attributes", "Any attribute in a table", "A foreign key", "A repeated value"], "answer": "A", "category": "Key Constraints", "explanation": "A Candidate Key is a minimal super key — it uniquely identifies records with no redundant attributes. Remove any attribute and it loses uniqueness."},
    {"q": "Which key is chosen from candidate keys?", "options": ["Foreign Key", "Primary Key", "Composite Key", "Super Key"], "answer": "B", "category": "Key Constraints", "explanation": "The Primary Key is selected from the available candidate keys. The database designer chooses the most suitable candidate key as the primary key."},
    {"q": "How many primary keys can a table have?", "options": ["One", "Two", "Many", "Unlimited"], "answer": "A", "category": "Key Constraints", "explanation": "A table can have exactly one primary key. This constraint ensures a single, definitive way to identify each record uniquely."},
    {"q": "A primary key cannot contain:", "options": ["Duplicate values", "Numbers", "Text", "Characters"], "answer": "A", "category": "Key Constraints", "explanation": "Primary keys must have unique values — no duplicates allowed. This uniqueness constraint is what makes them reliable identifiers."},
    {"q": "Primary key values must be:", "options": ["Unique", "Repeated", "Optional", "Random"], "answer": "A", "category": "Key Constraints", "explanation": "Every primary key value must be unique across all rows in the table. Additionally, primary keys cannot be NULL (entity integrity)."},
    {"q": "Which key connects two tables?", "options": ["Super Key", "Candidate Key", "Foreign Key", "Composite Key"], "answer": "C", "category": "Key Constraints", "explanation": "A Foreign Key creates a link between two tables by referencing the primary key of another table, establishing a parent-child relationship."},
    {"q": "A foreign key references:", "options": ["Candidate key", "Primary key of another table", "Composite key", "Super key"], "answer": "B", "category": "Key Constraints", "explanation": "A Foreign Key in one table references the Primary Key of another table. This ensures referential integrity between related tables."},
    {"q": "Which key can have multiple attributes together?", "options": ["Composite Key", "Super Key", "Candidate Key", "Primary Key"], "answer": "A", "category": "Key Constraints", "explanation": "A Composite Key is specifically defined as a key made up of two or more attributes combined to uniquely identify a record."},
    {"q": "Composite key consists of:", "options": ["One attribute", "Two or more attributes", "Three tables", "One table"], "answer": "B", "category": "Key Constraints", "explanation": "A Composite Key combines two or more columns/attributes to form a unique identifier when no single column alone can guarantee uniqueness."},
    {"q": "A candidate key that is not selected as primary key becomes:", "options": ["Alternate Key", "Foreign Key", "Composite Key", "Super Key"], "answer": "A", "category": "Key Constraints", "explanation": "Candidate keys not chosen as the primary key are called Alternate Keys. They could have served as primary keys but weren't selected."},
    {"q": "Which key ensures entity integrity?", "options": ["Primary Key", "Foreign Key", "Composite Key", "Super Key"], "answer": "A", "category": "Key Constraints", "explanation": "Entity integrity is ensured by the Primary Key constraint — it guarantees that every row is uniquely identifiable and has no NULL key values."},
    {"q": "Foreign key ensures:", "options": ["Entity integrity", "Referential integrity", "Data redundancy", "Data duplication"], "answer": "B", "category": "Key Constraints", "explanation": "Foreign keys ensure referential integrity — they guarantee that a value in one table must exist as a primary key value in the referenced table."},
    {"q": "DBMS stands for:", "options": ["Data Backup Management System", "Database Management System", "Data Memory System", "Database Mapping System"], "answer": "B", "category": "Database Concepts", "explanation": "DBMS stands for Database Management System — the software system that enables users to define, create, maintain, and control access to databases."},
    {"q": "A database is:", "options": ["Random collection of data", "Organized collection of related data", "Only numbers", "Only text"], "answer": "B", "category": "Database Concepts", "explanation": "A database is a systematically organized collection of related data, designed for efficient storage, retrieval, and management."},
    {"q": "DBMS helps in:", "options": ["Data storage", "Data retrieval", "Data management", "All of the above"], "answer": "D", "category": "Database Concepts", "explanation": "DBMS provides end-to-end data handling capabilities: storing data safely, retrieving it quickly, and managing it systematically."},
    {"q": "Data stored in rows and columns is called:", "options": ["Structured data", "Unstructured data", "Raw data", "Random data"], "answer": "A", "category": "Database Concepts", "explanation": "Structured data is organized in a defined format — typically rows and columns in a table — making it easy to search and analyze."},
    {"q": "Duplicate data is known as:", "options": ["Data isolation", "Data redundancy", "Data sharing", "Data processing"], "answer": "B", "category": "Database Concepts", "explanation": "Data redundancy refers to the unnecessary duplication of the same data across different locations, leading to wasted resources and inconsistency."},
    {"q": "DCL stands for:", "options": ["Data Command Language", "Data Control Language", "Database Control Language", "Data Column Language"], "answer": "B", "category": "DCL", "explanation": "DCL stands for Data Control Language — SQL commands (GRANT, REVOKE) that control access permissions and security on database objects."},
    {"q": "DCL is mainly used for:", "options": ["Creating tables", "Controlling database access", "Updating records", "Deleting data"], "answer": "B", "category": "DCL", "explanation": "DCL commands manage who can access what in the database — granting or revoking privileges for security and access control."},
    {"q": "Which command gives permission to users?", "options": ["GRANT", "REVOKE", "INSERT", "SELECT"], "answer": "A", "category": "DCL", "explanation": "GRANT is the DCL command that assigns specific privileges (SELECT, INSERT, UPDATE, etc.) to users or roles on database objects."},
    {"q": "Which command removes permission from users?", "options": ["GRANT", "REVOKE", "DROP", "ALTER"], "answer": "B", "category": "DCL", "explanation": "REVOKE is the DCL command that withdraws previously granted privileges from users or roles, restricting their database access."},
    {"q": "DCL commands mainly deal with:", "options": ["Database security", "Data insertion", "Data deletion", "Data retrieval"], "answer": "A", "category": "DCL", "explanation": "DCL commands are fundamentally about database security — controlling which users can perform which operations on which database objects."},
    {"q": "Which command is used to allow access to a database object?", "options": ["GRANT", "REVOKE", "DELETE", "UPDATE"], "answer": "A", "category": "DCL", "explanation": "GRANT allows (permits) specified users to access and perform operations on database objects like tables, views, and procedures."},
    {"q": "Which command withdraws privileges?", "options": ["GRANT", "REVOKE", "INSERT", "SELECT"], "answer": "B", "category": "DCL", "explanation": "REVOKE withdraws (removes) previously granted privileges. Syntax: REVOKE privilege ON object FROM user."},
    {"q": "Database permissions are called:", "options": ["Tables", "Privileges", "Queries", "Keys"], "answer": "B", "category": "DCL", "explanation": "In database systems, the permissions that control what a user can do are called privileges — e.g., SELECT privilege, INSERT privilege, etc."},
    {"q": "DCL commands manage:", "options": ["Data access control", "Data insertion", "Data deletion", "Table creation"], "answer": "A", "category": "DCL", "explanation": "DCL commands (GRANT and REVOKE) specifically manage data access control — determining who has permission to do what in the database."},
    {"q": "Example of DCL command:", "options": ["GRANT", "SELECT", "INSERT", "UPDATE"], "answer": "A", "category": "DCL", "explanation": "GRANT is a DCL command. SELECT is DQL, INSERT and UPDATE are DML commands. DCL only includes GRANT and REVOKE."},
    {"q": "SQL stands for:", "options": ["Structured Query Language", "Simple Query Language", "Standard Query List", "System Query Language"], "answer": "A", "category": "Mixed Concepts", "explanation": "SQL stands for Structured Query Language — the industry-standard language for communicating with relational database management systems."},
    {"q": "SQL is used to:", "options": ["Manage databases", "Retrieve data", "Insert data", "All of the above"], "answer": "D", "category": "Mixed Concepts", "explanation": "SQL is a comprehensive language for all database operations — managing structure, retrieving information, manipulating data, and controlling access."},
    {"q": "DDL commands include:", "options": ["CREATE", "ALTER", "DROP", "All of the above"], "answer": "D", "category": "Mixed Concepts", "explanation": "DDL (Data Definition Language) includes CREATE, ALTER, DROP, and TRUNCATE — all commands that define or modify database object structures."},
    {"q": "DML commands include:", "options": ["INSERT", "UPDATE", "DELETE", "All of the above"], "answer": "D", "category": "Mixed Concepts", "explanation": "DML (Data Manipulation Language) includes INSERT, UPDATE, and DELETE — commands that manipulate the data stored within database tables."},
    {"q": "Which command retrieves data from database?", "options": ["SELECT", "UPDATE", "DELETE", "INSERT"], "answer": "A", "category": "Mixed Concepts", "explanation": "SELECT is the DQL command for retrieving/querying data from tables. It's the most frequently used SQL command in practice."},
    {"q": "A table consists of:", "options": ["Rows and columns", "Only rows", "Only columns", "Only keys"], "answer": "A", "category": "Mixed Concepts", "explanation": "A database table is a two-dimensional structure consisting of rows (records/tuples) and columns (attributes/fields)."},
    {"q": "Each row in a table represents:", "options": ["Attribute", "Record", "Column", "Table"], "answer": "B", "category": "Mixed Concepts", "explanation": "Each row (tuple) in a table represents a single record — a complete set of related data for one entity instance."},
    {"q": "Each column in a table represents:", "options": ["Attribute", "Record", "Entity", "File"], "answer": "A", "category": "Mixed Concepts", "explanation": "Each column in a table represents an attribute (field) — a specific property or characteristic of the entity the table describes."},
    {"q": "A set of rows is called:", "options": ["Relation", "Attribute", "Key", "Index"], "answer": "A", "category": "Mixed Concepts", "explanation": "In relational database theory, a table (relation) is essentially a set of rows (tuples). The entire set of rows forms the relation."},
    {"q": "DBMS helps reduce:", "options": ["Data redundancy", "Data accuracy", "Data organization", "Data storage"], "answer": "A", "category": "Mixed Concepts", "explanation": "DBMS reduces data redundancy through normalization and centralized data management, eliminating unnecessary data duplication."},
    {"q": "A table without primary key may lead to:", "options": ["Data duplication", "Data integrity", "Data consistency", "Data security"], "answer": "A", "category": "Advanced", "explanation": "Without a primary key, there's no constraint to prevent duplicate rows, leading to data duplication and loss of data integrity."},
    {"q": "Referential integrity is maintained using:", "options": ["Primary Key", "Foreign Key", "Super Key", "Composite Key"], "answer": "B", "category": "Advanced", "explanation": "Referential integrity ensures that relationships between tables remain consistent. Foreign keys enforce this by requiring referenced values to exist."},
    {"q": "Super key may contain:", "options": ["Extra attributes", "Only minimal attributes", "Only one attribute", "No attribute"], "answer": "A", "category": "Advanced", "explanation": "A Super Key may include extra (unnecessary) attributes beyond what's needed for uniqueness. A Candidate Key is the minimal version."},
    {"q": "Candidate keys are derived from:", "options": ["Super keys", "Primary keys", "Composite keys", "Foreign keys"], "answer": "A", "category": "Advanced", "explanation": "Candidate keys are derived by removing redundant attributes from super keys — they are the minimal super keys that still ensure uniqueness."},
    {"q": "The process of assigning permissions to users is done using:", "options": ["GRANT", "REVOKE", "DELETE", "DROP"], "answer": "A", "category": "Advanced", "explanation": "GRANT is the SQL command used to assign (give) specific database permissions/privileges to users or roles."},
    {"q": "Removing user privileges is done by:", "options": ["REVOKE", "GRANT", "ALTER", "CREATE"], "answer": "A", "category": "Advanced", "explanation": "REVOKE removes previously granted database privileges from users or roles, restricting their access to database objects."},
    {"q": "Database security is handled by:", "options": ["DCL", "DML", "DDL", "TCL"], "answer": "A", "category": "Advanced", "explanation": "DCL (Data Control Language) handles database security through GRANT and REVOKE commands that control user access and permissions."},
    {"q": "Which key can reference another table?", "options": ["Foreign Key", "Primary Key", "Composite Key", "Candidate Key"], "answer": "A", "category": "Advanced", "explanation": "A Foreign Key is specifically designed to reference the primary key of another table, creating a link/relationship between two tables."},
    {"q": "The combination of two attributes forming a key is called:", "options": ["Composite Key", "Super Key", "Foreign Key", "Alternate Key"], "answer": "A", "category": "Advanced", "explanation": "A Composite Key is formed by combining two or more attributes to create a unique identifier for records in a table."},
    {"q": "A primary key must be:", "options": ["Unique", "NULL", "Duplicate", "Optional"], "answer": "A", "category": "Advanced", "explanation": "A primary key must be unique (no duplicates) and NOT NULL. These two constraints together ensure every record is uniquely identifiable."},
    {"q": "SQL commands for access control belong to:", "options": ["DCL", "DML", "DDL", "DQL"], "answer": "A", "category": "Advanced", "explanation": "Access control commands (GRANT, REVOKE) belong to DCL (Data Control Language), which manages database security and permissions."},
    {"q": "Which command is related to database privileges?", "options": ["GRANT", "INSERT", "UPDATE", "SELECT"], "answer": "A", "category": "Advanced", "explanation": "GRANT is the command directly related to database privileges — it assigns specific permissions to users for database operations."},
    {"q": "Candidate key that becomes main identifier is:", "options": ["Primary Key", "Composite Key", "Foreign Key", "Alternate Key"], "answer": "A", "category": "Advanced", "explanation": "When a candidate key is selected as the main unique identifier for a table, it becomes the Primary Key. Others become alternate keys."},
    {"q": "A key ensures:", "options": ["Data integrity", "Data duplication", "Data redundancy", "Data loss"], "answer": "A", "category": "Advanced", "explanation": "Keys ensure data integrity by enforcing uniqueness (primary key), referential relationships (foreign key), and preventing invalid data entry."},
    {"q": "DBMS improves:", "options": ["Data organization", "Data security", "Data retrieval", "All of the above"], "answer": "D", "category": "Advanced", "explanation": "DBMS provides comprehensive improvements across all aspects of data handling — organization, security, and retrieval efficiency."},
    {"q": "SQL commands that control user access belong to:", "options": ["DCL", "DML", "DDL", "DQL"], "answer": "A", "category": "Advanced", "explanation": "User access control commands (GRANT, REVOKE) are part of DCL (Data Control Language), the SQL category dedicated to security management."},
    {"q": "Which key is minimal super key?", "options": ["Candidate Key", "Foreign Key", "Composite Key", "Super Key"], "answer": "A", "category": "Advanced", "explanation": "A Candidate Key is the minimal version of a Super Key — it has no redundant attributes and still uniquely identifies every record."},
    {"q": "A foreign key ensures:", "options": ["Table relationship", "Data duplication", "Data redundancy", "Data deletion"], "answer": "A", "category": "Advanced", "explanation": "A Foreign Key establishes and ensures a relationship between two tables by referencing the primary key of the parent table."},
    {"q": "Which key uniquely identifies rows?", "options": ["Primary Key", "Foreign Key", "Composite Key", "Alternate Key"], "answer": "A", "category": "Advanced", "explanation": "The Primary Key is the definitive unique identifier for each row in a table. No two rows can have the same primary key value."},
    {"q": "A database table must ideally contain:", "options": ["Primary key", "Only foreign keys", "Only composite keys", "Only candidate keys"], "answer": "A", "category": "Advanced", "explanation": "Every well-designed database table should have a primary key to ensure each record is uniquely identifiable and maintain entity integrity."},
]

OPTION_LETTERS = ["A", "B", "C", "D"]


# ─────────────────────────────────────────────────────────────
# Helper Functions
# ─────────────────────────────────────────────────────────────

def shuffle_questions(questions):
    """Return a shuffled deep copy of the question list."""
    shuffled = copy.deepcopy(questions)
    random.shuffle(shuffled)
    return shuffled


def init_session_state():
    defaults = {
        "current_set": "Set 1",
        "set1_answers": {},
        "set2_answers": {},
        "set1_score": 0,
        "set2_score": 0,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val
    # Initialize shuffled question lists on first load
    if "set1_questions" not in st.session_state:
        st.session_state.set1_questions = shuffle_questions(SET1_QUESTIONS)
    if "set2_questions" not in st.session_state:
        st.session_state.set2_questions = shuffle_questions(SET2_QUESTIONS)


def get_questions():
    return st.session_state.set1_questions if st.session_state.current_set == "Set 1" else st.session_state.set2_questions

def get_answers_key():
    return "set1_answers" if st.session_state.current_set == "Set 1" else "set2_answers"

def get_score_key():
    return "set1_score" if st.session_state.current_set == "Set 1" else "set2_score"


def render_question(idx, q_data):
    """Render a single question card with instant click-to-answer."""
    answers = st.session_state[get_answers_key()]
    category = q_data["category"]
    question = q_data["q"]
    options = q_data["options"]
    correct_letter = q_data["answer"]
    explanation = q_data["explanation"]
    correct_idx = OPTION_LETTERS.index(correct_letter)
    correct_text = options[correct_idx]

    # Question card
    st.markdown(f"""
    <div class="glass-card">
        <span class="q-number">Q{idx + 1}</span>
        <span class="q-category">{category}</span>
        <div class="q-text">{question}</div>
    </div>
    """, unsafe_allow_html=True)

    already_answered = idx in answers

    if already_answered:
        # ── Show answered state with colored options ──
        selected = answers[idx]
        selected_idx = options.index(selected)
        selected_letter = OPTION_LETTERS[selected_idx]
        is_correct = selected_letter == correct_letter

        for i, opt in enumerate(options):
            letter = OPTION_LETTERS[i]
            if letter == correct_letter:
                css_class = "option-btn option-correct"
            elif letter == selected_letter and not is_correct:
                css_class = "option-btn option-wrong"
            else:
                css_class = "option-btn option-dim"
            st.markdown(f'<div class="{css_class}"><span class="letter">{letter}</span>{opt}</div>', unsafe_allow_html=True)

        # Feedback
        if is_correct:
            st.markdown(f"""
            <div class="correct-box">
                <span class="fb-title">✅ Correct!</span>
                <div class="fb-explain">💡 {explanation}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="wrong-box">
                <span class="fb-title">❌ Wrong — Correct answer: {correct_letter}) {correct_text}</span>
                <div class="fb-explain">💡 {explanation}</div>
            </div>
            """, unsafe_allow_html=True)
    else:
        # ── Show clickable option buttons ──
        cols = st.columns(1)
        for i, opt in enumerate(options):
            letter = OPTION_LETTERS[i]
            if st.button(
                f"{letter})  {opt}",
                key=f"opt_{st.session_state.current_set}_{idx}_{letter}",
                use_container_width=True,
            ):
                answers[idx] = opt
                selected_letter = letter
                if selected_letter == correct_letter:
                    st.session_state[get_score_key()] += 1
                st.rerun()

    st.markdown('<hr class="q-divider">', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# Main App
# ─────────────────────────────────────────────────────────────

def main():
    init_session_state()

    # ── Sidebar ──
    with st.sidebar:
        st.markdown("# 🗄️ DBMS Quiz")
        st.markdown("##### Master Database Concepts")
        st.markdown("---")

        set_choice = st.radio(
            "📋 Choose Question Set",
            ["Set 1", "Set 2"],
            index=0 if st.session_state.current_set == "Set 1" else 1,
            key="set_selector",
        )
        if set_choice != st.session_state.current_set:
            st.session_state.current_set = set_choice
            st.rerun()

        questions = get_questions()
        answers = st.session_state[get_answers_key()]
        score = st.session_state[get_score_key()]
        total = len(questions)
        answered = len(answers)

        st.markdown("---")
        st.markdown("### 📊 Progress")
        st.metric("Answered", f"{answered} / {total}")
        st.metric("Score", f"{score} / {answered}" if answered > 0 else "—")
        if answered > 0:
            pct = int((score / answered) * 100)
            st.metric("Accuracy", f"{pct}%")

        st.markdown("---")

        set_label = st.session_state.current_set
        if st.button(f"🔄 Reset & Shuffle {set_label}", use_container_width=True):
            if st.session_state.current_set == "Set 1":
                st.session_state.set1_answers = {}
                st.session_state.set1_score = 0
                st.session_state.set1_questions = shuffle_questions(SET1_QUESTIONS)
            else:
                st.session_state.set2_answers = {}
                st.session_state.set2_score = 0
                st.session_state.set2_questions = shuffle_questions(SET2_QUESTIONS)
            st.rerun()

        st.markdown("---")
        st.markdown("""
        <div style="text-align:center; padding-top:0.5rem;">
            <div style="color:#d4af37; font-size:0.85rem; font-family:'Playfair Display',serif; font-weight:600;">
                Made with ♛ by
            </div>
            <div style="color:#f5d76e; font-size:1rem; font-family:'Playfair Display',serif; font-weight:700; margin-top:2px;">
                Pravin Naidu
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Header ──
    set_info = {
        "Set 1": ("📚 DBMS MCQs — Set 1", "Basics · File Systems · DBMS · SQL · DDL · DML · DQL", 50),
        "Set 2": ("🔑 DBMS MCQs — Set 2", "Key Constraints · DCL · Mixed Concepts · Advanced", 60),
    }
    title, subtitle, count = set_info[st.session_state.current_set]

    st.markdown(f"""
    <div class="hero-header">
        <h1>{title}</h1>
        <p>{subtitle} — {count} Questions</p>
    </div>
    """, unsafe_allow_html=True)

    # ── Progress Bar ──
    questions = get_questions()
    answers = st.session_state[get_answers_key()]
    score = st.session_state[get_score_key()]
    total = len(questions)
    answered = len(answers)
    pct = int((answered / total) * 100) if total > 0 else 0

    st.markdown(f"""
    <div class="progress-container">
        <span class="score-text">⚜ Progress: {answered}/{total} answered &nbsp;·&nbsp; ✦ Score: {score}/{answered if answered else '—'}</span>
        <div class="progress-bar-track">
            <div class="progress-bar-fill" style="width: {pct}%;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Completion Card ──
    if answered == total:
        accuracy = int((score / total) * 100)
        if accuracy >= 80:
            emoji, msg = "👑", "Outstanding! You've mastered this set!"
        elif accuracy >= 60:
            emoji, msg = "⚜", "Great job! Keep practicing to improve!"
        elif accuracy >= 40:
            emoji, msg = "💪", "Good effort! Review the explanations to learn more."
        else:
            emoji, msg = "📖", "Keep studying! Review the explanations carefully."

        st.markdown(f"""
        <div class="completion-card">
            <div class="emoji">{emoji}</div>
            <div class="score-big">Quiz Complete! — {score}/{total} ({accuracy}%)</div>
            <div class="msg">{msg}</div>
        </div>
        """, unsafe_allow_html=True)

    # ── Questions grouped by category ──
    categories = []
    seen = set()
    for q in questions:
        if q["category"] not in seen:
            categories.append(q["category"])
            seen.add(q["category"])

    for cat in categories:
        st.markdown(f'<div class="cat-header">📂 {cat}</div>', unsafe_allow_html=True)
        for idx, q_data in enumerate(questions):
            if q_data["category"] == cat:
                render_question(idx, q_data)


if __name__ == "__main__":
    main()
