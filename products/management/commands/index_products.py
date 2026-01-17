from django.core.management.base import BaseCommand
from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from products.models import Product 

class Command(BaseCommand):
    help = 'Index products using Ollama for AI Search'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('Starting indexing process...'))

        # 1. جلب المنتجات من الداتابيز
        products = Product.objects.all()
        
        if not products.exists():
            self.stdout.write(self.style.ERROR('No products found in database!'))
            return

        documents = []
        self.stdout.write(f"Processing {len(products)} products...")

        # 2. تجهيز البيانات (Documents)
        for product in products:
            category_name = product.category.name if product.category else "General"
            
            content = (
                f"Product Name: {product.name}\n"
                f"Description: {product.description}\n"
                f"Category: {category_name}\n"
                f"Price: {product.price} EGP"
            )
            
            doc = Document(
                page_content=content,
                metadata={"product_id": product.id}
            )
            documents.append(doc)
        MODEL_NAME = "llama2" 
        self.stdout.write(f"Loading Ollama model: {MODEL_NAME}...")
        
        embeddings = OllamaEmbeddings(model=MODEL_NAME)

        self.stdout.write("Creating vector embeddings... (This might take time on CPU)")
        
        try:
            vectorstore = FAISS.from_documents(documents, embeddings)
            
            # 5. الحفظ محلياً
            FOLDER_NAME = "faiss_index_ollama"
            vectorstore.save_local(FOLDER_NAME)
            
            self.stdout.write(self.style.SUCCESS(f'Successfully indexed {len(products)} products to folder "{FOLDER_NAME}"'))
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error creating index: {str(e)}'))