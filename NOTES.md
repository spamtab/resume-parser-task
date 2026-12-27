rough architecture:-

have 20 resume.txt files, have their actual velues (name,email,skills) in a json file.
make a python program which takes the 20 resumes, one by one parses them and predicts output in a json.
the prediction is done through a local LLM model served through llama.cpp
compare the predicted and actual values

terminal 1 - serve the local LLM
llama serve -hf Qwen/Qwen2.5-1.5B-Instruct-GGUF:Q4_K_M

to stop the service - llama service stop

terminal 2 - run the resume parser python script
python3 main.py
then the evaluations script: python3 evaluation.py

Other options:-
Using spacy library and regex: too much customization for each type of resume(overfitting)
