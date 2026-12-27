from faster_whisper import WhisperModel
import soundfile as sf
m=WhisperModel('small.en',device='cpu',compute_type='int8')
for n in range(1,11):
    s,_=m.transcribe(sf.read(f'w{n}.wav',dtype='float32')[0],word_timestamps=True,condition_on_previous_text=False)
    print('== clip',n,flush=True)
    for x in s: print(f'  {x.start:.2f}-{x.end:.2f} p={x.avg_logprob:.2f} ns={x.no_speech_prob:.2f} {x.text}',flush=True)
