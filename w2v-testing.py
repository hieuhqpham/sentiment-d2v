# NLP tasks
from gensim.models import word2vec as w2v
import logging 

logging.basicConfig(format='%(asctime)s : %(levelname)s : %(message)s', level=logging.INFO)

# initialze word vector space
sentences = w2v.Text8Corpus('ml_data/text8')
model = w2v.Word2Vec(sentences, size = 200)

model.most_similar(positive = ["woman", "king"], negative = ["man"], topn = 5)
model.most_similar(['man'])
model.save('ml_model/text8.model')

model.save_word2vec_format('ml_model/text.model.bin', binary=True)
model.most_similar(['girl', 'father'], ['boy'], topn=3)

more_examples = ["software websites hardware", "life beautiful death", "hunting gathering humans"] 

for example in more_examples:
   a, b, x = example.split()
   predicted = model.most_similar([x, b], [a])[0][0]
   print "'%s' is to '%s' as '%s' is to '%s'" % (a, b, x, predicted)