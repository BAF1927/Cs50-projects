Throughout the experimentation process, I began with a foundational model based on the lecture's sample code (model1). The initial results were subpar, indicating a loss of 3.5028 and an accuracy of 0.0562. This prompted the need for modifications to enhance its performance.

My first significant alteration involved duplicating the convolutional and pooling layers in model 2. Astonishingly, this led to a substantial improvement, with the loss decreasing to 0.1628 and the accuracy soaring to 0.9570. Encouraged by this success, I ventured to triple the model's capacity in model 3. However, this resulted in a diminished accuracy of 0.9061 despite a reduced loss of 0.3364.

Realizing the significance of filter quantity, I explored the impact of doubling and later reducing filters. Surprisingly, altering the filter count didn't significantly affect the original model (model 4: loss - 3.5035, accuracy - 0.0544). However, in model 5, by strategically increasing filters in conjunction with duplicated layers, I achieved remarkable progress: a loss of 0.1147 and an accuracy of 0.9714.

Further optimizations involved adjusting kernel sizes. Model 6 with reduced kernel sizes exhibited a modest decline in accuracy (0.9217) and increased loss (0.2632). Conversely, augmenting kernel sizes in model 7 led to a significant drop in accuracy (0.0562) and a high loss (3.4990).

Pooling layers were also scrutinized. Model 8 with a larger pool size resulted in a loss of 0.3132 and an accuracy of 0.9111, whereas adjusting to a smaller pool size in model 9 notably enhanced performance (loss - 0.2224, accuracy - 0.9491).

Evaluating the effect of hidden layer sizes in models 10 and 11 showed marginal improvements or declines in accuracy and loss. Model 12, a combination of optimal adjustments learned from previous iterations, emerged as the pinnacle. Utilizing 50 filters initially, followed by a 1x1 max pool and subsequent evaluation with 64 filters twice by a 2x2 max pool, resulted in an impressive accuracy of 0.9899 and a minimal loss of 0.0548.

This iterative process provided insights into the delicate balance between precision and computational time in AI. It underscored the value of experimenting with diverse model architectures to augment an AI's efficacy across multifarious tasks. Detailed models and configurations can be found below the code, starting from line 164.
