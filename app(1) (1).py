import { useState, useEffect } from "react";

const GRADES = ["A", "B", "C", "D", "E"];
const ROLES = ["브레인", "리더", "메이커", "서포터", "탐구"];
const SKILLS = ["읽기", "쓰기", "말하기", "듣기"];
const LEADS = ["리드", "따라감", "상황따라"];

const SAMPLE_NAMES = [
  "김민준","이서준","박지호","최현우","정우진","한승민","오동현","신재원","임준혁","강민재",
  "윤성훈","장현수","홍준서","노태양","문지훈","배성민","권도윤","남기현","유재혁","조원준",
  "서동현","심준호","황재원","전민혁","안성준","송재현","류도현","엄태준","원민서","곽재영"
];

const TEAM_COLORS = [
  { border: "#c2255c", bg: "#fff0f6", text: "#c2255c", emoji: "🔴" },
  { border: "#e8590c", bg: "#fff4e6", text: "#e8590c", emoji: "🟠" },
  { border: "#2f9e44", bg: "#ebfbee", text: "#2f9e44", emoji: "🟢" },
  { border: "#1971c2", bg: "#e7f5ff", text: "#1971c2", emoji: "🔵" },
  { border: "#7048e8", bg: "#f3f0ff", text: "#7048e8", emoji: "🟣" },
  { border: "#e67700", bg: "#fff9db", text: "#e67700", emoji: "🟡" },
];

const ROLE_STYLES = {
  브레인: { bg: "#e7f5ff", color: "#1971c2" },
  리더: { bg: "#fff4e6", color: "#e8590c" },
  메이커: { bg: "#fff0f6", color: "#c2255c" },
  서포터: { bg: "#ebfbee", color: "#2f9e44" },
  탐구: { bg: "#f3f0ff", color: "#7048e8" },
};

const GRADE_STYLES = {
  A: { bg: "#fff5f5", color: "#e03131" },
  B: { bg: "#fff4e6", color: "#f76707" },
  C: { bg: "#ebfbee", color: "#2f9e44" },
  D: { bg: "#e7f5ff", color: "#1971c2" },
  E: { bg: "#f3f0ff", color: "#7048e8" },
};

function makeSampleStudents() {
  return SAMPLE_NAMES.map((name, i) => ({
    id: i,
    num: i + 1,
    name,
    grade: GRADES[Math.floor(i / 6)],
    role: ROLES[i % 5],
    skill: SKILLS[i % 4],
    lead: LEADS[i % 3],
    team: null,
  }));
}

// ─── FORM TAB ──────────────────────────────────────────────
function FormTab({ onSubmit }) {
  const [step, setStep] = useState(1);
  const [done, setDone] = useState(false);
  const [form, setForm] = useState({ name: "", num: "", skill: "", study: "", role: "", lead: "", friend1: "", friend2: "", avoid: "" });

  const set = (k, v) => setForm(f => ({ ...f, [k]: v }));
  const progress = step * 25;

  const RadioGroup = ({ name, options, icons }) => (
    <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
      {options.map((opt, i) => (
        <label key={opt} style={{
          display: "flex", alignItems: "center", gap: 10, padding: "10px 14px",
          borderRadius: 10, border: `1.5px solid ${form[name] === opt ? "#3b5bdb" : "#e2e8f0"}`,
          background: form[name] === opt ? "#e8edff" : "#fff", cursor: "pointer", fontSize: 14,
        }}>
          <input type="radio" name={name} checked={form[name] === opt} onChange={() => set(name, opt)}
            style={{ accentColor: "#3b5bdb", width: 16, height: 16 }} />
          {icons?.[i]} {opt}
        </label>
      ))}
    </div>
  );

  const Btn = ({ children, onClick, secondary }) => (
    <button onClick={onClick} style={{
      flex: 1, padding: "12px 0", borderRadius: 10, border: "none", cursor: "pointer",
      background: secondary ? "#e2e8f0" : "#3b5bdb", color: secondary ? "#1a1a2e" : "#fff",
      fontWeight: 700, fontSize: 15, fontFamily: "inherit",
    }}>{children}</button>
  );

  const submit = () => {
    onSubmit({ ...form });
    setDone(true);
  };

  if (done) return (
    <div style={{ background: "#fff", borderRadius: 16, padding: 32, boxShadow: "0 4px 24px rgba(59,91,219,.1)", textAlign: "center" }}>
      <div style={{ fontSize: 56, marginBottom: 12 }}>🎉</div>
      <div style={{ fontSize: 22, fontWeight: 700, color: "#3b5bdb", marginBottom: 8 }}>제출 완료!</div>
      <div style={{ color: "#6b7280", fontSize: 14 }}>선생님께서 모둠을 구성할 때 참고할게요.<br />잠시 후 모둠 발표가 있을 거예요!</div>
      <div style={{ marginTop: 24, padding: 16, background: "#e8edff", borderRadius: 12, fontSize: 14, color: "#3b5bdb" }}>
        📖 <strong>오늘의 영어 한마디</strong><br /><br />
        <em style={{ fontSize: 16 }}>"Every expert was once a beginner."</em><br />
        <span style={{ color: "#6b7280" }}>모든 전문가도 처음에는 초보자였다.</span>
      </div>
    </div>
  );

  return (
    <div style={{ background: "#fff", borderRadius: 16, padding: 28, boxShadow: "0 4px 24px rgba(59,91,219,.1)" }}>
      <div style={{ fontWeight: 700, fontSize: 17, marginBottom: 4 }}>📝 영어 수업 모둠 구성 설문</div>
      <div style={{ fontSize: 12, color: "#6b7280", marginBottom: 14 }}>1학년 영어 | 선생님께서 모둠 구성 시 활용합니다</div>
      <div style={{ height: 6, background: "#e2e8f0", borderRadius: 3, marginBottom: 20 }}>
        <div style={{ height: "100%", width: `${progress}%`, background: "#3b5bdb", borderRadius: 3, transition: "width .3s" }} />
      </div>

      {step === 1 && (
        <>
          <div style={{ marginBottom: 16 }}>
            <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 6 }}>이름 <span style={{ color: "#f76707" }}>*</span></label>
            <input value={form.name} onChange={e => set("name", e.target.value)} placeholder="본명을 입력하세요"
              style={{ width: "100%", padding: "10px 14px", borderRadius: 10, border: "1.5px solid #e2e8f0", fontSize: 14, fontFamily: "inherit", outline: "none" }} />
          </div>
          <div style={{ marginBottom: 20 }}>
            <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 6 }}>번호 <span style={{ color: "#f76707" }}>*</span></label>
            <input type="number" value={form.num} onChange={e => set("num", e.target.value)} placeholder="출석 번호"
              style={{ width: "100%", padding: "10px 14px", borderRadius: 10, border: "1.5px solid #e2e8f0", fontSize: 14, fontFamily: "inherit", outline: "none" }} />
          </div>
          <Btn onClick={() => { if (!form.name) { alert("이름을 입력해주세요!"); return; } setStep(2); }}>다음 →</Btn>
        </>
      )}

      {step === 2 && (
        <>
          <div style={{ marginBottom: 16 }}>
            <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 8 }}>내가 가장 잘하는 영어 활동은? <span style={{ color: "#f76707" }}>*</span></label>
            <RadioGroup name="skill" options={["읽기 (Reading)", "쓰기 (Writing)", "말하기 (Speaking)", "듣기 (Listening)"]} icons={["📖","✏️","🎤","👂"]} />
          </div>
          <div style={{ marginBottom: 20 }}>
            <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 8 }}>영어 공부할 때 주로 어떻게 하나요? <span style={{ color: "#f76707" }}>*</span></label>
            <RadioGroup name="study" options={["혼자 문제 풀고 분석한다","친구와 같이 공부한다","영어 영상을 즐겨 본다","단어·문법 위주로 외운다"]} />
          </div>
          <div style={{ display: "flex", gap: 10 }}>
            <Btn secondary onClick={() => setStep(1)}>← 이전</Btn>
            <Btn onClick={() => setStep(3)}>다음 →</Btn>
          </div>
        </>
      )}

      {step === 3 && (
        <>
          <div style={{ marginBottom: 16 }}>
            <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 8 }}>모둠 활동에서 나는 주로? <span style={{ color: "#f76707" }}>*</span></label>
            <RadioGroup name="role" options={["아이디어·분석을 담당한다","진행·발표를 주도한다","분위기를 띄우고 중재한다","꼼꼼히 정리·기록한다","자료 조사·배경 지식을 담당한다"]} icons={["🧠","🔥","🎉","📝","🌍"]} />
          </div>
          <div style={{ marginBottom: 20 }}>
            <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 8 }}>모둠에서 나는? <span style={{ color: "#f76707" }}>*</span></label>
            <RadioGroup name="lead" options={["리드하는 편이다","따라가는 편이다","상황에 따라 다르다"]} />
          </div>
          <div style={{ display: "flex", gap: 10 }}>
            <Btn secondary onClick={() => setStep(2)}>← 이전</Btn>
            <Btn onClick={() => setStep(4)}>다음 →</Btn>
          </div>
        </>
      )}

      {step === 4 && (
        <>
          <div style={{ padding: "10px 14px", background: "#e8edff", borderRadius: 10, fontSize: 13, color: "#3b5bdb", marginBottom: 16 }}>
            💡 이 정보는 모둠 구성 참고용이에요. 반드시 반영되지는 않아요!
          </div>
          {[["friend1","오늘 가장 많이 이야기한 친구 이름"],["friend2","같은 팀이 되고 싶은 친구 이름"],["avoid","함께하면 힘들 것 같은 친구 이름 (선생님만 봐요)"]].map(([k, label]) => (
            <div key={k} style={{ marginBottom: 14 }}>
              <label style={{ fontSize: 13, fontWeight: 600, display: "block", marginBottom: 6 }}>{label}</label>
              <input value={form[k]} onChange={e => set(k, e.target.value)} placeholder="이름 (없으면 비워도 돼요)"
                style={{ width: "100%", padding: "10px 14px", borderRadius: 10, border: "1.5px solid #e2e8f0", fontSize: 14, fontFamily: "inherit", outline: "none" }} />
            </div>
          ))}
          <div style={{ display: "flex", gap: 10, marginTop: 8 }}>
            <Btn secondary onClick={() => setStep(3)}>← 이전</Btn>
            <Btn onClick={submit}>✅ 제출하기</Btn>
          </div>
        </>
      )}
    </div>
  );
}

// ─── SHEET TAB ──────────────────────────────────────────────
function SheetTab({ students, setStudents, onGoResult }) {
  const updateGrade = (id, val) => setStudents(prev => prev.map(s => s.id === id ? { ...s, grade: val } : s));
  const updateTeam = (id, val) => setStudents(prev => prev.map(s => s.id === id ? { ...s, team: val ? parseInt(val) : null } : s));

  const autoAssign = () => {
    let updated = [...students];
    GRADES.forEach(g => {
      const group = updated.filter(s => s.grade === g).sort(() => Math.random() - .5);
      group.forEach((s, i) => { s.team = (i % 6) + 1; });
    });
    // Fix leader conflicts
    for (let t = 1; t <= 6; t++) {
      let leaders = updated.filter(s => s.team === t && s.lead === "리드");
      while (leaders.length > 1) {
        const out = leaders.pop();
        const swapIn = updated.find(s => s.team !== t && s.lead !== "리드" && s.grade === out.grade);
        if (swapIn) { const old = swapIn.team; swapIn.team = t; out.team = old; leaders = updated.filter(s => s.team === t && s.lead === "리드"); }
        else break;
      }
    }
    setStudents(updated);
  };

  const conflicts = students.filter(s => {
    if (!s.team || s.lead !== "리드") return false;
    return students.filter(t => t.team === s.team && t.lead === "리드").length > 1;
  }).length;

  const submitted = 0; // demo

  return (
    <div>
      {/* Stats */}
      <div style={{ display: "flex", gap: 12, marginBottom: 20, flexWrap: "wrap" }}>
        {[["전체 학생", students.length, "#3b5bdb"],["팀 수", 6, "#2f9e44"],["조정 필요", conflicts, conflicts > 0 ? "#f76707" : "#2f9e44"]].map(([label, val, color]) => (
          <div key={label} style={{ flex: 1, minWidth: 90, background: "#fff", borderRadius: 12, padding: 16, boxShadow: "0 4px 24px rgba(59,91,219,.08)", textAlign: "center" }}>
            <div style={{ fontSize: 28, fontWeight: 700, color }}>{val}</div>
            <div style={{ fontSize: 12, color: "#6b7280", marginTop: 2 }}>{label}</div>
          </div>
        ))}
      </div>

      {/* Alert */}
      {conflicts > 0 && (
        <div style={{ padding: "10px 14px", background: "#fff4e6", borderRadius: 10, fontSize: 13, color: "#e8590c", borderLeft: "3px solid #e8590c", marginBottom: 16 }}>
          ⚠️ 리더형이 같은 팀에 중복된 경우가 {conflicts}건 있어요. 자동 팀 배정을 다시 시도하거나 직접 조정해주세요.
        </div>
      )}

      <div style={{ background: "#fff", borderRadius: 16, padding: 20, boxShadow: "0 4px 24px rgba(59,91,219,.08)" }}>
        <div style={{ fontWeight: 700, fontSize: 15, marginBottom: 14 }}>📊 학생 목록 & 팀 배정</div>

        {/* Toolbar */}
        <div style={{ display: "flex", gap: 8, marginBottom: 14, flexWrap: "wrap" }}>
          {[
            { label: "⚡ 자동 팀 배정", fn: autoAssign, primary: true },
            { label: "🎯 모둠 결과 보기", fn: onGoResult, success: true },
            { label: "🔄 초기화", fn: () => setStudents(prev => prev.map(s => ({ ...s, team: null }))), },
          ].map(({ label, fn, primary, success }) => (
            <button key={label} onClick={fn} style={{
              padding: "8px 14px", borderRadius: 8, border: "1.5px solid",
              borderColor: primary ? "#3b5bdb" : success ? "#2f9e44" : "#e2e8f0",
              background: primary ? "#3b5bdb" : success ? "#2f9e44" : "#fff",
              color: primary || success ? "#fff" : "#374151",
              cursor: "pointer", fontSize: 13, fontWeight: 600, fontFamily: "inherit",
            }}>{label}</button>
          ))}
        </div>

        {/* Table */}
        <div style={{ overflowX: "auto", borderRadius: 10, border: "1.5px solid #e2e8f0" }}>
          <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 13, minWidth: 640 }}>
            <thead>
              <tr style={{ background: "#f8fafc" }}>
                {["번호","이름","등급","성향","영어강점","리드","팀"].map(h => (
                  <th key={h} style={{ padding: "10px 12px", textAlign: "left", fontWeight: 600, color: "#6b7280", fontSize: 12, borderBottom: "1.5px solid #e2e8f0", whiteSpace: "nowrap" }}>{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {students.map(s => {
                const isConflict = s.lead === "리드" && s.team && students.filter(t => t.team === s.team && t.lead === "리드").length > 1;
                return (
                  <tr key={s.id} style={{ background: isConflict ? "#fff5f5" : "transparent" }}>
                    <td style={{ padding: "8px 12px", borderBottom: "1px solid #f1f5f9", color: "#6b7280" }}>{s.num}</td>
                    <td style={{ padding: "8px 12px", borderBottom: "1px solid #f1f5f9", fontWeight: 600 }}>{s.name}</td>
                    <td style={{ padding: "8px 12px", borderBottom: "1px solid #f1f5f9" }}>
                      <select value={s.grade} onChange={e => updateGrade(s.id, e.target.value)}
                        style={{ border: "none", background: GRADE_STYLES[s.grade]?.bg, color: GRADE_STYLES[s.grade]?.color, fontWeight: 700, borderRadius: 20, padding: "2px 8px", cursor: "pointer", fontFamily: "inherit", fontSize: 13 }}>
                        {GRADES.map(g => <option key={g} value={g}>{g}</option>)}
                      </select>
                    </td>
                    <td style={{ padding: "8px 12px", borderBottom: "1px solid #f1f5f9" }}>
                      <span style={{ background: ROLE_STYLES[s.role]?.bg, color: ROLE_STYLES[s.role]?.color, borderRadius: 20, padding: "2px 9px", fontSize: 12, fontWeight: 500 }}>{s.role}</span>
                    </td>
                    <td style={{ padding: "8px 12px", borderBottom: "1px solid #f1f5f9", color: "#374151" }}>{s.skill}</td>
                    <td style={{ padding: "8px 12px", borderBottom: "1px solid #f1f5f9", color: isConflict ? "#e03131" : "#374151", fontWeight: isConflict ? 700 : 400 }}>{s.lead}</td>
                    <td style={{ padding: "8px 12px", borderBottom: "1px solid #f1f5f9" }}>
                      <select value={s.team || ""} onChange={e => updateTeam(s.id, e.target.value)}
                        style={{ border: "1.5px solid #e2e8f0", borderRadius: 8, padding: "3px 8px", cursor: "pointer", fontFamily: "inherit", fontSize: 13 }}>
                        <option value="">-</option>
                        {[1,2,3,4,5,6].map(t => <option key={t} value={t}>{t}팀</option>)}
                      </select>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

// ─── RESULT TAB ─────────────────────────────────────────────
function ResultTab({ students }) {
  const assigned = students.filter(s => s.team);
  if (assigned.length === 0) return (
    <div style={{ padding: "14px 16px", background: "#e8edff", borderRadius: 10, fontSize: 14, color: "#3b5bdb" }}>
      💡 교사 시트에서 "자동 팀 배정" 후 "모둠 결과 보기"를 눌러주세요.
    </div>
  );

  return (
    <div>
      <div style={{ padding: "10px 14px", background: "#ebfbee", borderRadius: 10, fontSize: 13, color: "#2f9e44", borderLeft: "3px solid #2f9e44", marginBottom: 20 }}>
        ✅ 모둠 구성이 완료되었습니다! 아래 팀 카드를 학생들에게 보여주세요.
      </div>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(260px, 1fr))", gap: 16 }}>
        {[1,2,3,4,5,6].map((t, ti) => {
          const members = students.filter(s => s.team === t);
          if (!members.length) return null;
          const c = TEAM_COLORS[ti];
          return (
            <div key={t} style={{ background: "#fff", borderRadius: 14, padding: 20, boxShadow: "0 4px 24px rgba(0,0,0,.07)", borderTop: `4px solid ${c.border}` }}>
              <div style={{ fontWeight: 700, fontSize: 16, marginBottom: 14 }}>
                {c.emoji} {t}팀 <span style={{ fontWeight: 400, color: "#6b7280", fontSize: 13 }}>({members.length}명)</span>
              </div>
              {members.map(m => (
                <div key={m.id} style={{ display: "flex", alignItems: "center", justifyContent: "space-between", padding: "8px 0", borderBottom: "1px solid #f1f5f9" }}>
                  <div>
                    <span style={{ fontWeight: 600, fontSize: 14 }}>{m.name}</span>
                    <span style={{ color: "#9ca3af", fontSize: 12, marginLeft: 6 }}>{m.num}번</span>
                  </div>
                  <div style={{ display: "flex", gap: 5, alignItems: "center" }}>
                    <span style={{ background: GRADE_STYLES[m.grade]?.bg, color: GRADE_STYLES[m.grade]?.color, borderRadius: "50%", width: 24, height: 24, display: "flex", alignItems: "center", justifyContent: "center", fontSize: 12, fontWeight: 700 }}>{m.grade}</span>
                    <span style={{ background: ROLE_STYLES[m.role]?.bg, color: ROLE_STYLES[m.role]?.color, borderRadius: 20, padding: "2px 8px", fontSize: 11, fontWeight: 500 }}>{m.role}</span>
                  </div>
                </div>
              ))}
            </div>
          );
        })}
      </div>
    </div>
  );
}

// ─── MAIN ────────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("form");
  const [students, setStudents] = useState(makeSampleStudents());
  const [submissions, setSubmissions] = useState(0);

  const handleFormSubmit = (data) => { setSubmissions(n => n + 1); };
  const goResult = () => setTab("result");

  const TABS = [
    { key: "form", label: "📋 학생 설문 폼" },
    { key: "sheet", label: "📊 교사 시트" },
    { key: "result", label: "🎯 모둠 결과" },
  ];

  return (
    <div style={{ fontFamily: "'Noto Sans KR', 'Apple SD Gothic Neo', sans-serif", background: "#f0f4ff", minHeight: "100vh", padding: "28px 16px 60px" }}>
      <div style={{ maxWidth: 900, margin: "0 auto" }}>
        <div style={{ marginBottom: 24 }}>
          <h1 style={{ fontSize: 22, fontWeight: 700, color: "#3b5bdb", marginBottom: 4 }}>🏫 영어 모둠 구성 도구</h1>
          <p style={{ fontSize: 13, color: "#6b7280" }}>학생 성향 파악 → 자동 팀 배분 → 결과 확인까지 한 번에</p>
        </div>

        {/* Tabs */}
        <div style={{ display: "flex", gap: 8, marginBottom: 24, flexWrap: "wrap" }}>
          {TABS.map(({ key, label }) => (
            <button key={key} onClick={() => setTab(key)} style={{
              padding: "9px 20px", borderRadius: 30, border: `2px solid ${tab === key ? "#3b5bdb" : "#e2e8f0"}`,
              background: tab === key ? "#3b5bdb" : "#fff", color: tab === key ? "#fff" : "#6b7280",
              cursor: "pointer", fontSize: 13, fontWeight: 600, fontFamily: "inherit", transition: "all .2s",
            }}>{label}</button>
          ))}
        </div>

        {tab === "form" && <FormTab onSubmit={handleFormSubmit} />}
        {tab === "sheet" && <SheetTab students={students} setStudents={setStudents} onGoResult={goResult} />}
        {tab === "result" && <ResultTab students={students} />}
      </div>
    </div>
  );
}

