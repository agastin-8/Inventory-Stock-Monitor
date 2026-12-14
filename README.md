# 📦 Inventory Stock Monitor & AI Reorder Drafter

An AI-powered inventory management application built with Python and Streamlit. It helps shop owners monitor product stock, identify low-stock items, update inventory, and generate professional reorder messages using AI.

## 🚀 Features

- **Inventory Dashboard** – View total products, low-stock items, and total stock units.
- **CSV Upload** – Upload inventory data using CSV files.
- **Low Stock Detection** – Automatically identify products below the minimum stock threshold.
- **Product Search** – Search products by name.
- **Category Filter** – Filter products based on their categories.
- **Stock Management** – Update product quantities.
- **Delete Products** – Remove unwanted products from inventory.
- **Data Visualization** – View stock quantity and inventory value charts.
- **AI Reorder Drafter** – Generate professional reorder messages using the Groq API.
- **Download Reports** – Download generated reorder drafts and updated inventory CSV files.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Pandas | Inventory data processing |
| Groq API | AI-powered reorder message generation |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
Inventory_Monitor/
│
├── app.py
├── inventory.csv
├── requirements.txt
├── .env
├── .gitignore
│
└── utils/
    ├── __init__.py
    ├── inventory.py
    └── ai_agent.py
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/agastin-8/Inventory-Stock-Monitor.git
```

### 2. Navigate to the project folder

```bash
cd Inventory-Stock-Monitor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the [Groq Console](https://console.groq.com/).

**Important:** Never upload your `.env` file or API key to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 📊 Sample Inventory CSV

Your inventory CSV should contain these columns:

```csv
Product,Quantity,Price,Category
Laptop,5,45000,Electronics
Mouse,25,500,Accessories
Keyboard,8,1200,Accessories
Monitor,3,12000,Electronics
Headphones,15,2000,Accessories
```

## 🤖 AI Reorder Drafter

The AI module analyzes low-stock product details and generates professional reorder messages based on the user's additional instructions.

## 🔮 Future Improvements

- User authentication and role management
- Database integration
- Inventory transaction history
- Email notifications for low-stock products
- Cloud deployment
- Advanced inventory analytics

## 👨‍💻 Developer

**AGASTIN J.**

Student & Developer

- GitHub: [agastin-8](https://github.com/agastin-8)

## 📄 License

This project is created for educational and learning purposes. 
