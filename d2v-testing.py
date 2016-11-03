# gensim modules
from gensim import utils
from gensim.models.doc2vec import LabeledSentence
from gensim.models import Doc2Vec

# numpy
import numpy

# random
from random import shuffle

# classifier
from sklearn.linear_model import LogisticRegression

import logging 

logging.basicConfig(format='%(asctime)s : %(levelname)s : %(message)s', level=logging.INFO)

class LabeledLineSentence(object):
    def __init__(self, sources):
        self.sources = sources
        
        flipped = {}
        
        # make sure that keys are unique
        for key, value in sources.items():
            if value not in flipped:
                flipped[value] = [key]
            else:
                raise Exception('Non-unique prefix encountered')
    
    def __iter__(self):
        for source, prefix in self.sources.items():
            with utils.smart_open(source) as fin:
                for item_no, line in enumerate(fin):
                    yield LabeledSentence(utils.to_unicode(line).split(), [prefix + '_%s' % item_no])
    
    def to_array(self):
        self.sentences = []
        for source, prefix in self.sources.items():
            with utils.smart_open(source) as fin:
                for item_no, line in enumerate(fin):
                    self.sentences.append(LabeledSentence(utils.to_unicode(line).split(), [prefix + '_%s' % item_no]))
        return self.sentences
    
    def sentences_perm(self):
        shuffle(self.sentences)
        return self.sentences

def d2vTrain():
    sources = {'test-neg.txt':'TEST_NEG', 'test-pos.txt':'TEST_POS', 'train-neg.txt':'TRAIN_NEG', 'train-pos.txt':'TRAIN_POS', 'train-unsup.txt':'TRAIN_UNS'}

    sentences = LabeledLineSentence(sources)

    model = Doc2Vec(min_count=1, window=10, size=100, sample=1e-4, negative=5, workers=8)

    model.build_vocab(sentences.to_array())

    for epoch in range(10):
        model.train(sentences.sentences_perm())

    model.save('res/imdb.d2v')

TRAIN_SIZE = 12500
TEST_SIZE = 12500
DATA_SIZE = 25000

def d2vTest():
    model = Doc2Vec.load('res/imdb.d2v')
    train_arrays = numpy.zeros((DATA_SIZE, 100))
    train_labels = numpy.zeros(DATA_SIZE)
    for i in range(TRAIN_SIZE):
        prefix_train_pos = 'TRAIN_POS_' + str(i)
        train_arrays[i] = model.docvecs[prefix_train_pos]        
        train_labels[i] = 1
        # from TRAIN_SIZE to TRAIN_SIZE * 2 - 1
        prefix_train_neg = 'TRAIN_NEG_' + str(i)
        train_arrays[TRAIN_SIZE + i] = model.docvecs[prefix_train_neg]
        train_labels[TRAIN_SIZE + i] = 0

    test_arrays = numpy.zeros((DATA_SIZE, 100))
    test_labels = numpy.zeros(DATA_SIZE)

    for i in range(TEST_SIZE):
        prefix_test_pos = 'TEST_POS_' + str(i)
        test_arrays[i] = model.docvecs[prefix_test_pos]
        test_labels[i] = 1
        # from TEST_SIZE to TEST_SIZE * 2 - 1
        prefix_test_neg = 'TEST_NEG_' + str(i)
        test_arrays[TEST_SIZE + i] = model.docvecs[prefix_test_neg]
        test_labels[TEST_SIZE + i] = 0

    # simple classifier
    # LogisticRegression(C=1.0, class_weight=None, dual=False, fit_intercept=True, intercept_scaling=1, penalty='l2', random_state=None, tol=0.0001)
    classifier = LogisticRegression()
    classifier.fit(train_arrays, train_labels)
    return classifier.score(test_arrays, test_labels)

#d2vTrain()
print(d2vTest())