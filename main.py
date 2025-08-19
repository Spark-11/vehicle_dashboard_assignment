import streamlit as st
import os
import sys
import importlib.util

current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')

def import_module_from_path(module_name, file_path):
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def load_modules():
    """Load all required modules, after adding src to sys.path"""
    if src_dir not in sys.path:
        sys.path.insert(0, src_dir)
    modules = {}
    
    # module paths
    module_paths = {
        'data_collection': os.path.join(src_dir, 'data_collection.py'),
        'data_processing': os.path.join(src_dir, 'data_processing.py'),
        'dashboard': os.path.join(src_dir, 'dashboard.py')
    }
    
    for name, path in module_paths.items():
        if not os.path.exists(path):
            st.error(f"❌ File not found: {path}")
            return None
        try:
            modules[name] = import_module_from_path(name, path)
            st.success(f"✅ Loaded {name}")
        except Exception as e:
            st.error(f"❌ Failed to load {name}: {e}")
            return None
    
    return modules

def setup_data(modules):
    """Setup data if not exists"""
    data_file = os.path.join(current_dir, 'data', 'vehicle_registrations.csv')
    
    if not os.path.exists(data_file):
        st.info("🚀 Setting up data for the first time...")
        
        os.makedirs(os.path.join(current_dir, 'data'), exist_ok=True)
        
        scraper = modules['data_collection'].VahanDataScraper()
        df = scraper.create_sample_data()
        scraper.save_data(df, 'vehicle_registrations.csv')
        
        st.success("✅ Data setup completed!")
        st.rerun()
    
    if 'df' not in st.session_state:
        try:
            processor = modules['data_processing'].DataProcessor(data_file)
            processor.calculate_yoy_growth()
            processor.calculate_qoq_growth()
            st.session_state.df = processor.df
            st.session_state.processor = processor
            st.success(f"✅ Data loaded: {len(st.session_state.df)} records")
        except Exception as e:
            st.error(f"❌ Error loading data: {str(e)}")
            return False
    
    return True

def main():
    """Main application entry point"""
    st.set_page_config(
        page_title="Vehicle Registration Dashboard",
        page_icon="🚗",
        layout="wide"
    )
    
    st.title("🚗 Vehicle Registration Analytics Dashboard")
    
    with st.spinner("Loading modules..."):
        modules = load_modules()
    
    if not modules:
        st.error("❌ Failed to load required modules. Please check file structure.")
        st.info("Expected structure:\n``````")
        return
    
    if setup_data(modules):
        try:
            modules['dashboard'].main()
        except Exception as e:
            st.error(f"❌ Dashboard error: {str(e)}")
    else:
        st.error("❌ Failed to setup data.")

if __name__ == "__main__":
    main()
