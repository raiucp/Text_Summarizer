"""Shared FrequencySummarizer with cached stopwords for fast summarization."""
import nltk
from collections import defaultdict
from string import punctuation
from heapq import nlargest
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

# Cache stopwords at module level (loaded once)
_STOPWORDS = None


def _get_stopwords():
    global _STOPWORDS
    if _STOPWORDS is None:
        _STOPWORDS = set(stopwords.words('english') + list(punctuation))
    return _STOPWORDS


class FrequencySummarizer:
    def __init__(self, min_cut=0.1, max_cut=0.9):
        """
        Initialize the text summarizer.
        Words that have a frequency term lower than min_cut
        or higher than max_cut will be ignored.
        """
        self._min_cut = min_cut
        self._max_cut = max_cut
        self._stopwords = _get_stopwords()

    def _compute_frequencies(self, word_sent):
        """
        Compute the frequency of each word.
        Returns filtered and normalized frequency dict.
        """
        freq = defaultdict(int)
        for s in word_sent:
            for word in s:
                if word not in self._stopwords:
                    freq[word] += 1

        if not freq:
            return {}

        m = float(max(freq.values()))
        # Build filtered dict in one pass (no deepcopy needed)
        return {
            w: count / m
            for w, count in freq.items()
            if self._min_cut < count / m < self._max_cut
        }

    def summarize(self, text, n):
        """
        Return a list of n sentences which represent the summary of text.
        """
        sents = sent_tokenize(text)
        if n > len(sents):
            n = len(sents)
        if n == 0:
            return []

        word_sent = [word_tokenize(s.lower()) for s in sents]
        freq = self._compute_frequencies(word_sent)

        ranking = defaultdict(int)
        for i, sent in enumerate(word_sent):
            for w in sent:
                if w in freq:
                    ranking[i] += freq[w]

        sents_idx = nlargest(n, ranking, key=ranking.get)
        return [sents[j] for j in sents_idx]
