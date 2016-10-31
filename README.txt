Python Development

Information:
	Tutorials for Word2Vector and Doc2Vector
	Tutorials for http://linanqiu.github.io/2015/10/07/word2vec-sentiment/ 
	Include parsing files to extract sentences and remove punctuations (different from author's dataset)
	Dataset: Imdb from Cornell University - https://www.cs.cornell.edu/people/pabo/movie-review-data/
	Receive a slight better score than origin paper. I suspect this improvement came from different parsing methods

Requirements:
	1. Python2
	2. Numpy + MKL for Scipy
	http://www.lfd.uci.edu/~gohlke/pythonlibs/#numpy
	download appropriate package then copy and PASTE into folder: python2/lib/site-packages/ 
	3. Gensim
	through easy_install, anaconda, pip, etc.
	4. Sklearn
	5. A few hours (~3h) to train models with 50 epoches

Instruction:	
	Source code is straightforward

Reading Recommendations:
	Mikolov et al. Distributed Representations of Words and Phrases and their Compositionality. Advances in neural information processing systems. 2013; 3111-3119. 
	Jeffrey Pennington, Richard Socher, and Christopher D.Manning. Glove: Global Vectors for Word Representation. The 2015 Conference on Empirical Methods on Natural Language Processing. 25 October 2015; 14: 1532-43.
	Quoc V. Le, Tomas Mikolov. Distributed Representations of Sentences and Documents. https://arxiv.org/abs/1405.4053
	Author's Source Code: https://github.com/linanqiu/word2vec-sentiments
