from tasks.generate_image_task import GenerateImageTask

if __name__ == "__main__":
    user_prompt = input("Describe the image you want to generate: ")
    task = GenerateImageTask()
    result = task.run(user_prompt)
    print("✅ Task complete!")
    print(f"Image saved to: {result['image_path']}")
    print(result['qc'])
