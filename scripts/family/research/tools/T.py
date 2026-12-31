# T.A[title] = the Hebrew article's text (raw), by its title
import pickle
_T=pickle.load(open('/tmp/claude-0/s/483723518809/scratchpad/w/chp.pkl','rb'))
A={k.split('/')[-1][:-5]:v for k,v in _T.items() if k.startswith('articles/') and k.endswith('.wiki')}
EN={k.split('/')[-1][:-5]:v for k,v in _T.items() if k.startswith('en/articles/') and k.endswith('.wiki')}
