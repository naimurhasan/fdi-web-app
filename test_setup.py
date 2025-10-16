#!/usr/bin/env python3
"""
Simple test script to verify the FDI Web App setup
Run this to ensure everything is working before starting the server
"""

import sys
import os

def test_imports():
    """Test that all required packages are installed."""
    print("🧪 Testing Python package imports...")
    
    required_packages = [
        ('fastapi', 'FastAPI'),
        ('uvicorn', 'Uvicorn'),
        ('pydantic', 'Pydantic'),
        ('tensorflow', 'TensorFlow'),
        ('sklearn', 'Scikit-learn'),
        ('numpy', 'NumPy'),
        ('pandas', 'Pandas'),
        ('joblib', 'Joblib'),
        ('jinja2', 'Jinja2'),
    ]
    
    failed = []
    for package, name in required_packages:
        try:
            __import__(package)
            print(f"   ✅ {name}")
        except ImportError:
            print(f"   ❌ {name} - NOT INSTALLED")
            failed.append(name)
    
    if failed:
        print(f"\n❌ Missing packages: {', '.join(failed)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    print("✅ All packages installed successfully!\n")
    return True


def test_files():
    """Test that all required files exist."""
    print("📁 Testing file structure...")
    
    required_files = [
        'main.py',
        'fdi_predictor.py',
        'requirements.txt',
        'models/fdi_model_1_ultra_wide.keras',
        'models/fdi_model_2_multi_branch.keras',
        'models/fdi_model_3_deep_residual.keras',
        'models/fdi_scaler.pkl',
        'models/fdi_feature_names.json',
        'models/fdi_model_metadata.json',
        'templates/index.html',
        'static/app.js',
        'symmetry-supplementary.csv',
    ]
    
    failed = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"   ✅ {file_path}")
        else:
            print(f"   ❌ {file_path} - NOT FOUND")
            failed.append(file_path)
    
    if failed:
        print(f"\n❌ Missing files: {', '.join(failed)}")
        return False
    
    print("✅ All required files present!\n")
    return True


def test_model_loading():
    """Test that the model can be loaded."""
    print("🤖 Testing model loading...")
    
    try:
        from fdi_predictor import FDIPredictor
        predictor = FDIPredictor()
        print("   ✅ Models loaded successfully")
        
        # Test model info
        info = predictor.get_model_info()
        print(f"   ✅ Model accuracy: {info['accuracy']}%")
        print(f"   ✅ Number of models: {info['num_models']}")
        print(f"   ✅ Number of features: {info['num_features']}")
        
        print("✅ Model loading test passed!\n")
        return True
        
    except Exception as e:
        print(f"   ❌ Error loading models: {e}")
        return False


def test_prediction():
    """Test that predictions work."""
    print("🔮 Testing prediction functionality...")
    
    try:
        from fdi_predictor import FDIPredictor
        predictor = FDIPredictor()
        
        # Create test data
        test_features = {
            'Access to finance': 25.0,
            'Access to land': 10.0,
            'Business licenses and permits': 15.0,
            'Corruption': 20.0,
            'Courts': 12.0,
            'Crime, theft and disorder': 8.0,
            'Customs and trade regulations': 10.0,
            'Electricity': 18.0,
            'Inadequately educated workforce': 30.0,
            'Labor regulations': 15.0,
            'Political instability': 22.0,
            'Practices of the informal sector': 25.0,
            'Tax administration': 14.0,
            'Tax rates': 35.0,
            'Transportation': 20.0
        }
        
        result = predictor.predict(test_features)
        
        print(f"   ✅ Prediction: {result['classification']}")
        print(f"   ✅ Confidence: {result['confidence']}")
        print(f"   ✅ Probability: {result['probability']:.3f}")
        
        print("✅ Prediction test passed!\n")
        return True
        
    except Exception as e:
        print(f"   ❌ Error making prediction: {e}")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("🚀 FDI WEB APP - SETUP VERIFICATION")
    print("=" * 60)
    print()
    
    tests = [
        ("Package Imports", test_imports),
        ("File Structure", test_files),
        ("Model Loading", test_model_loading),
        ("Prediction", test_prediction),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with error: {e}\n")
            results.append((test_name, False))
    
    # Summary
    print("=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    all_passed = True
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status}: {test_name}")
        if not result:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("🎉 ALL TESTS PASSED!")
        print("\n✨ Your FDI Web App is ready to run!")
        print("\n🚀 Start the application with:")
        print("   python main.py")
        print("\n🌐 Then open: http://localhost:8000")
    else:
        print("❌ SOME TESTS FAILED")
        print("\n🔧 Please fix the issues above before running the application.")
        print("\n💡 Common solutions:")
        print("   1. Install packages: pip install -r requirements.txt")
        print("   2. Check that all files were copied correctly")
        print("   3. Ensure you're in the fdi-web-app directory")
    
    print()
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
