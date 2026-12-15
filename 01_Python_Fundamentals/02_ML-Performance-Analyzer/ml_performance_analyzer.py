dataset_name = input("Enter the dataset name: ")
dataset_category = input("Enter the dataset category (e.g., Classification, Regression, Clustering): ")
sample_size = input("Enter the number of samples in the dataset: ")
missing_values = input("Enter the number of missing values in the dataset: ")
duplicate_records = input("Enter the number of duplicate records in the dataset: ")

try:
    sample_size = int(sample_size)
    missing_values = int(missing_values)
    duplicate_records = int(duplicate_records)
except ValueError:
            print("Invalid input for sample size, missing values, or duplicate records. Please enter numeric values.")

else:
    if(sample_size>0 and missing_values>=0 and duplicate_records>=0 and missing_values<=sample_size and duplicate_records<=sample_size and dataset_category.lower() in ["classification", "regression", "clustering"]):
        valid_samples = sample_size - missing_values
        records_requiring_attention = missing_values + duplicate_records
        missing_percentage = (missing_values / sample_size) * 100
        duplicate_percentage = (duplicate_records / sample_size) * 100
        if missing_percentage < 5 and duplicate_percentage < 5:
            dataset_quality = "Excellent"
        elif missing_percentage < 15 and duplicate_percentage < 10:
            dataset_quality = "Good"
        else:
            dataset_quality = "Needs Cleaning"

        dataset_ready = missing_percentage < 5 and duplicate_percentage < 5  

        model_name = input("Enter the model name: ")
        training_accuracy = input("Enter the training accuracy(0 to 1): ") 
        # Training accuracy tells us how many predictions the model gets correct on its training dataset.
        testing_accuracy = input("Enter the testing accuracy(0 to 1): ")
        # Testing accuracy tells us how many predictions the model gets correct on previously unseen testing data.
        training_loss = input("Enter the training loss: ")
        # Training loss is a measure of how well the model is performing on the training dataset. A lower loss indicates better performance.
        testing_loss = input("Enter the testing loss: ")
        # Testing loss is a measure of how well the model is performing on the testing dataset. A lower loss indicates better performance.

        try:
            training_accuracy = float(training_accuracy)
            testing_accuracy = float(testing_accuracy)
            training_loss = float(training_loss)
            testing_loss = float(testing_loss)
        except ValueError:
                    print("Invalid input for accuracy or loss. Please enter numeric values.")

        else:
            if 0 <= training_accuracy <= 1 and 0 <= testing_accuracy <= 1 and training_loss >= 0 and testing_loss >= 0:
               training_accuracy_percentage = training_accuracy * 100
               testing_accuracy_percentage = testing_accuracy * 100
               accuracy_difference = abs(training_accuracy_percentage - testing_accuracy_percentage)
               loss_difference = abs(training_loss - testing_loss)
               if testing_accuracy>=0.90 and testing_loss<0.05:
                    model_performance = "Excellent"
               elif testing_accuracy>=0.80 and testing_loss<0.10:
                    model_performance = "Good"
               elif testing_accuracy>=0.70:
                    model_performance = "Average"
               else:
                    model_performance = "Needs Improvement"

               # Check for overfitting: If the training accuracy is significantly higher than the testing accuracy, it may indicate that the model is overfitting to the training data.
               # Overfitting means that the model performs well on the training data but poorly on unseen testing data, indicating that it has learned noise or irrelevant patterns from the training data rather than generalizing well to new data.
               if training_accuracy - testing_accuracy > 0.10:
                   overfitting = "Warning: Possible Overfitting Detected."

               else:
                   overfitting = "No significant overfitting detected."    

               print("\n======== DATASET ANALYSIS ========\n")
               print(f"Dataset Name: {dataset_name}")
               print(f"Category: {dataset_category}\n")

               print(f"Total Samples: {sample_size}")
               print(f"Valid Samples: {valid_samples}\n")

               print(f"Missing Values: {missing_values}")
               print(f"Missing Values Percentage: {missing_percentage:.2f}%\n")

               print(f"Duplicate Records: {duplicate_records}")
               print(f"Duplicate Records Percentage: {duplicate_percentage:.2f}%\n")
               print(f"Records Requiring Attention: {records_requiring_attention}\n")
               print(f"Dataset Quality: {dataset_quality}")
               print(f"Dataset Ready for Training: {'Yes' if dataset_ready else 'No'}")

               print("\n================= MODEL EVALUATION ==================\n")

               print(f"Model Name: {model_name}\n")

               print(f"Training Accuracy: {training_accuracy_percentage:.2f}%")
               print(f"Testing Accuracy: {testing_accuracy_percentage:.2f}%\n")

               print(f"Training Loss: {training_loss:.3f}")
               print(f"Testing Loss: {testing_loss:.3f}\n")

               print(f"Accuracy Difference: {accuracy_difference:.2f} percentage points")
               print(f"Loss Difference: {loss_difference:.4f}\n")

               print(f"Model Performance: {model_performance}")
               print(f"Overfitting Status:\n{overfitting}")
               print("\n==================================\n")

            else:
                print("Invalid input for accuracy or loss. Please ensure accuracy is between 0 and 1, and loss is non-negative.")

    else:
        print("Invalid input for dataset details. Please ensure sample size is positive, missing values and duplicate records are non-negative and do not exceed sample size, and category is one of Classification, Regression, or Clustering.")               