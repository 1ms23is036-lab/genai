questions = {
    1: {
        "question": "What is Machine Learning?",
        "concepts": [
            {
                "name": "Computers learn",
                "keywords": ["computers learn", "machines learn", "systems learn"],
                "weight": 2
            },
            {
                "name": "Patterns",
                "keywords": ["patterns", "relationships", "trends"],
                "weight": 2
            },
            {
                "name": "Data",
                "keywords": ["data", "datasets", "information"],
                "weight": 2
            },
            {
                "name": "Predictions",
                "keywords": ["predictions", "predict outcomes", "forecast"],
                "weight": 2
            },
            {
                "name": "Without explicit programming",
                "keywords": [
                    "without explicit programming",
                    "without manual programming",
                    "without being explicitly programmed"
                ],
                "weight": 2
            }
        ],
        "wrong": [
            "machine learning does not require data",
            "every rule must be manually programmed"
        ]
    },

    2: {
        "question": "What is Supervised Learning?",
        "concepts": [
            {
                "name": "Training a model",
                "keywords": ["training a model", "trains a model", "model training"],
                "weight": 2
            },
            {
                "name": "Labeled data",
                "keywords": ["labeled data", "labelled data", "known labels"],
                "weight": 3
            },
            {
                "name": "Learning input-output relationships",
                "keywords": ["input output", "input-output", "input and output"],
                "weight": 2
            },
            {
                "name": "Making predictions",
                "keywords": ["predictions", "predict outputs", "predict results"],
                "weight": 3
            }
        ],
        "wrong": [
            "uses only unlabeled data",
            "does not use labels"
        ]
    },

    3: {
        "question": "What is Overfitting?",
        "concepts": [
            {
                "name": "Training data",
                "keywords": ["training data", "training dataset"],
                "weight": 2
            },
            {
                "name": "Memorizing data",
                "keywords": ["memorizes", "memorises", "memorizing", "memorising"],
                "weight": 3
            },
            {
                "name": "Poor performance on unseen data",
                "keywords": [
                    "poor performance on unseen data",
                    "performs poorly on unseen data",
                    "poor generalization",
                    "poor generalisation"
                ],
                "weight": 3
            },
            {
                "name": "Learning noise",
                "keywords": ["learns noise", "noise in training data"],
                "weight": 2
            }
        ],
        "wrong": [
            "always performs well on unseen data",
            "improves generalization on every dataset"
        ]
    }
}