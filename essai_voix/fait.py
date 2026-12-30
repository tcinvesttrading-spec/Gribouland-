import sys, json, os, gc, re, difflib, unicodedata, time, numpy as np, torch, soundfile as sf, librosa
from huggingface_hub import snapshot_download
from qwen_tts import Qwen3TTSModel
from faster_whisper import WhisperModel
nom = sys.argv[1]; ins = json.load(open("essai_voix/voix.json"))[nom]; os.makedirs("out", exist_ok=True); torch.set_num_threads(os.cpu_count())
def prend(r):
    for e in range(8):
        try: return snapshot_download(r, max_workers=2)
        except Exception as x: print("attente", str(x)[:80], flush=True); time.sleep(20 + 20 * e)
R = "Coucou, moi, c'est Gribi. Tu veux jouer avec moi ? Super ! Alors, on y va. Regarde bien, et compte avec moi. Un, deux, trois. Bravo, on a réussi !"
T = ["Coucou, les amis ! C'est moi, Gribi !", "Aujourd'hui, on compte les cadeaux du Père Noël. Tu m'aides ?", "Un cadeau ! Deux cadeaux ! Trois cadeaux !", "Trois ! Bravo ! Tu es trop fort !"]
w = WhisperModel("small", device="cpu", compute_type="int8")
n = lambda t: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", re.sub(r"\b1\b", "un", re.sub(r"\b2\b", "deux", re.sub(r"\b3\b", "trois", t.lower())))).encode("ascii", "ignore").decode())
def note(a, sr, t):
    x = librosa.resample(a, orig_sr=sr, target_sr=16000); d = " ".join(s.text for s in w.transcribe(x, language="fr", beam_size=5)[0])
    f, _, _ = librosa.pyin(x, fmin=120, fmax=800, sr=16000, frame_length=1024); f = f[~np.isnan(f)]
    return difflib.SequenceMatcher(None, n(t), n(d)).ratio(), float(np.median(f)), float(12 * np.std(np.log2(f))), d
m = Qwen3TTSModel.from_pretrained(prend("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign"), device_map="cpu", dtype=torch.float32); B = []
for g in (3, 14, 25, 36, 47):
    torch.manual_seed(g); o, sr = m.generate_voice_design(text=R, instruct=ins, language="French", max_new_tokens=260); a = np.asarray(o[0], np.float32); r, h, v, d = note(a, sr, R)
    print(nom, "graine", g, round(len(a) / sr, 1), "s juste", round(r, 2), "hauteur", round(h), "vie", round(v, 1), "|", d, flush=True); B.append((r + .02 * min(v, 6) - .15 * (len(a) / sr > 18) - .006 * max(0, h - 290) - .01 * max(0, 215 - h), g, a, sr)); sf.write(f"out/{nom}_g{g}.wav", a, sr)
_, g, a, sr = max(B, key=lambda x: x[0]); sf.write(f"out/{nom}_ref.wav", a, sr); del m; gc.collect()
m = Qwen3TTSModel.from_pretrained(prend("Qwen/Qwen3-TTS-12Hz-1.7B-Base"), device_map="cpu", dtype=torch.float32); p = m.create_voice_clone_prompt(ref_audio=f"out/{nom}_ref.wav", ref_text=R); J = []
for i, t in enumerate(T):
    best = None
    for e in range(5):
        torch.manual_seed(50 * e + i); t0 = time.time(); o, sr = m.generate_voice_clone(text=t if e % 2 == 0 else t.replace(" !", "."), language="French", voice_clone_prompt=p, max_new_tokens=130); a = np.asarray(o[0], np.float32); r, h, v, d = note(a, sr, t); s = r + .02 * min(v, 6) - .006 * max(0, h - 310)
        if best is None or s > best[0]: best = (s, a, r, h, v, d)
        if r > .93 and h < 320: break
    a = best[1]; on = np.where(np.abs(a) > .012)[0]; a = a[max(0, on[0] - 600):on[-1] + 2400]; sf.write(f"out/{nom}_{i}.wav", a, sr); J.append([t, round(best[2], 2), round(best[3]), round(best[4], 1), best[5], round(time.time() - t0)]); print(J[-1], flush=True)
json.dump({"graine": g, "phrases": J}, open(f"out/{nom}.json", "w"), ensure_ascii=False)
