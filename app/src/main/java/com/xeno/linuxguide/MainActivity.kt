package com.xeno.linuxguide

import android.app.Activity
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.content.SharedPreferences
import android.graphics.Color
import android.graphics.Typeface
import android.graphics.drawable.GradientDrawable
import android.view.animation.DecelerateInterpolator
import android.view.animation.TranslateAnimation
import android.view.animation.AlphaAnimation
import android.view.animation.AnimationSet
import android.os.Bundle
import android.text.Editable
import android.text.TextWatcher
import android.view.Gravity
import android.view.View
import android.widget.*

class MainActivity : Activity() {
    private lateinit var prefs: SharedPreferences
    private lateinit var root: LinearLayout
    private lateinit var content: ScrollView
    private lateinit var body: LinearLayout
    private var screen = "home"

    private val bg = Color.parseColor("#000000")
    private val card = Color.parseColor("#B30A1E33")   // glass
    private val card2 = Color.parseColor("#CC0D2A45")  // glass deep
    private val strokeSoft = Color.parseColor("#4D00E5FF")
    private val neon = Color.parseColor("#00E5FF")
    private val blue = Color.parseColor("#2196F3")
    private val gold = Color.parseColor("#FFC107")
    private val textC = Color.parseColor("#E8F6FF")
    private val muted = Color.parseColor("#8FB8CC")
    private val red = Color.parseColor("#FF5252")

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        prefs = getSharedPreferences("xeno_guide", Context.MODE_PRIVATE)
        root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            background = GradientDrawable(
                GradientDrawable.Orientation.TL_BR,
                intArrayOf(Color.parseColor("#000000"), Color.parseColor("#02101F"),
                    Color.parseColor("#03263D"), Color.parseColor("#000000")))
        }
        content = ScrollView(this)
        body = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(dp(16), dp(12), dp(16), dp(24))
        }
        content.addView(body)
        root.addView(content, LinearLayout.LayoutParams(-1, -1))
        setContentView(root)
        showHome()
    }

    override fun onBackPressed() {
        if (screen != "home") showHome() else super.onBackPressed()
    }

    private fun dp(v: Int) = (v * resources.displayMetrics.density).toInt()

    private fun rounded(color: Int, radius: Int = 14, stroke: Int = neon): GradientDrawable =
        GradientDrawable().apply {
            setColor(color); cornerRadius = dp(radius).toFloat()
            setStroke(dp(1), stroke)
        }

    private fun tv(s: String, size: Float = 15f, color: Int = textC, bold: Boolean = false,
                   mono: Boolean = false, center: Boolean = false): TextView =
        TextView(this).apply {
            text = s; textSize = size; setTextColor(color)
            if (bold) setTypeface(typeface, Typeface.BOLD)
            if (mono) typeface = Typeface.MONOSPACE
            if (center) gravity = Gravity.CENTER
            setLineSpacing(0f, 1.32f)
            if (bold) letterSpacing = 0.02f
        }

    private fun spacer(h: Int = 10) = View(this).apply {
        layoutParams = LinearLayout.LayoutParams(-1, dp(h))
    }

    private fun cardBox(): LinearLayout = LinearLayout(this).apply {
        orientation = LinearLayout.VERTICAL
        background = GradientDrawable(GradientDrawable.Orientation.TL_BR,
            intArrayOf(Color.parseColor("#CC0E2C47"), Color.parseColor("#99061424"))).apply {
            cornerRadius = dp(18).toFloat(); setStroke(dp(1), strokeSoft)
        }
        elevation = dp(4).toFloat()
        setPadding(dp(16), dp(14), dp(16), dp(14))
        layoutParams = LinearLayout.LayoutParams(-1, -2).apply { bottomMargin = dp(12) }
    }

    // Staggered fade + rise animation for the freshly built screen.
    private fun animateIn() {
        for (i in 0 until body.childCount) {
            val v = body.getChildAt(i)
            val set = AnimationSet(true).apply {
                addAnimation(AlphaAnimation(0f, 1f))
                addAnimation(TranslateAnimation(0f, 0f, dp(18).toFloat(), 0f))
                duration = 320; startOffset = (i * 35).toLong().coerceAtMost(420)
                interpolator = DecelerateInterpolator()
                fillAfter = true
            }
            v.startAnimation(set)
        }
    }

    private fun chipBtn(label: String, onClick: () -> Unit): Button = Button(this).apply {
        text = label; textSize = 13f; setTextColor(bg)
        background = rounded(neon, 20, neon)
        setPadding(dp(12), dp(6), dp(12), dp(6))
        layoutParams = LinearLayout.LayoutParams(-2, -2).apply {
            rightMargin = dp(8); bottomMargin = dp(8)
        }
        setOnClickListener { onClick() }
    }

    private fun ghostBtn(label: String, onClick: () -> Unit): Button = Button(this).apply {
        text = label; textSize = 13f; setTextColor(neon)
        background = rounded(card2, 20, blue)
        setPadding(dp(12), dp(6), dp(12), dp(6))
        layoutParams = LinearLayout.LayoutParams(-2, -2).apply {
            rightMargin = dp(8); bottomMargin = dp(8)
        }
        setOnClickListener { onClick() }
    }

    private fun copy(text: String) {
        val cm = getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
        cm.setPrimaryClip(ClipData.newPlainText("xeno", text))
        Toast.makeText(this, "Copied ✓", Toast.LENGTH_SHORT).show()
    }

    private fun setOf(key: String): MutableSet<String> =
        prefs.getStringSet(key, emptySet())!!.toMutableSet()

    private fun toggleIn(key: String, value: String): Boolean {
        val s = setOf(key)
        val added = if (s.contains(value)) { s.remove(value); false } else { s.add(value); true }
        prefs.edit().putStringSet(key, s).apply()
        return added
    }

    private fun keyOf(t: Tool) = t.cat + "::" + t.name

    private fun toolByKey(k: String): Tool? = ToolDb.tools.firstOrNull { keyOf(it) == k }

    private fun header(title: String, sub: String) {
        val row = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL; gravity = Gravity.CENTER_VERTICAL }
        try {
            val logo = ImageView(this).apply {
                setImageResource(R.drawable.xeno_logo)
                layoutParams = LinearLayout.LayoutParams(dp(64), dp(64)).apply { rightMargin = dp(14) }
                background = rounded(card2, 16, strokeSoft)
                setPadding(dp(4), dp(4), dp(4), dp(4))
                scaleType = ImageView.ScaleType.CENTER_CROP
            }
            row.addView(logo)
        } catch (e: Exception) { }
        val col = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        col.addView(tv(title, 22f, neon, bold = true))
        col.addView(tv(sub, 13f, muted))
        row.addView(col)
        body.addView(row)
        body.addView(spacer(12))
    }

    private fun showHome() {
        screen = "home"
        body.removeAllViews()
        header("XENO LINUX GUIDE BOOK", "v3.0 • বাংলা গাইডসহ • XENO Technology")
        val uniq = ToolDb.tools.map { it.name }.toSet().size
        val stats = cardBox()
        stats.addView(tv("📚 $uniq+ Linux tools • ${ToolDb.tools.size} guides • ${ToolDb.categories.size} categories", 15f, gold, bold = true))
        stats.addView(tv("🇧🇩 প্রতিটি টুলের গাইডে সহজ বাংলায় ব্যাখ্যা আছে। Offline encyclopedia — search by tool, command, purpose, category, error, এমনকি বাংলায়ও (যেমন: নেটওয়ার্ক, পাসওয়ার্ড, ফাইল)। Security tools: authorized use only.", 13f, muted))
        body.addView(stats)

        val search = EditText(this).apply {
            hint = "🔍 Search / খুঁজুন: nmap, নেটওয়ার্ক, পাসওয়ার্ড, python..."
            setHintTextColor(muted); setTextColor(textC); textSize = 15f
            background = rounded(card2, 14, blue)
            setPadding(dp(14), dp(12), dp(14), dp(12))
            layoutParams = LinearLayout.LayoutParams(-1, -2).apply { bottomMargin = dp(10) }
        }
        body.addView(search)
        val resultsBox = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL }
        body.addView(resultsBox)
        search.addTextChangedListener(object : TextWatcher {
            override fun afterTextChanged(s: Editable?) {
                val q = s?.toString()?.trim()?.lowercase() ?: ""
                resultsBox.removeAllViews()
                if (q.length < 2) return
                val hits = searchTools(q).take(40)
                val cfgHits = ConfigDb.configs.filter { (it.title+" "+it.file+" "+it.path+" "+it.bangla).lowercase().contains(q) || q.contains("config") }
                for (cfg in cfgHits) resultsBox.addView(configCard(cfg))
                resultsBox.addView(tv("${hits.size} result(s) for \"$q\"", 14f, neon, bold = true))
                resultsBox.addView(spacer(6))
                for (t in hits) resultsBox.addView(toolCard(t))
                if (hits.isEmpty()) resultsBox.addView(tv("No match. Try: scan, python, backup, wifi, database, error words.", 14f, muted))
            }
            override fun beforeTextChanged(s: CharSequence?, a: Int, b: Int, c: Int) {}
            override fun onTextChanged(s: CharSequence?, a: Int, b: Int, c: Int) {}
        })

        val nav = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        nav.addView(chipBtn("🎓 Lessons") { showLessons() })
        nav.addView(chipBtn("⭐ Favorites") { showSaved("favorites", "⭐ Favorites") })
        nav.addView(chipBtn("⚙️ Config") { showConfigs() })
        body.addView(nav)
        val nav2 = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        nav2.addView(ghostBtn("🔖 Bookmarks") { showSaved("bookmarks", "🔖 Bookmarks") })
        nav2.addView(ghostBtn("🕘 Recent") { showRecent() })
        nav2.addView(ghostBtn("🔥 Top Tools") { showList("🔥 Top Tools", topTools()) })
        body.addView(nav2)
        body.addView(spacer(6))
        body.addView(tv("Categories", 18f, neon, bold = true))
        body.addView(spacer(8))
        for (cat in ToolDb.categories) {
            val count = ToolDb.tools.count { it.cat == cat }
            val c = cardBox()
            c.addView(tv("${catIcon(cat)}  $cat", 16f, textC, bold = true))
            c.addView(tv(Bangla.catNameBn(cat), 13f, neon))
            c.addView(tv("$count guides • tap to open", 13f, muted))
            c.setOnClickListener { showList(cat, ToolDb.tools.filter { it.cat == cat }) }
            body.addView(c)
        }
        content.scrollTo(0, 0)
        animateIn()
    }

    private fun catIcon(cat: String): String = when {
        cat.contains("Basics") -> "🐧"; cat.contains("Terminal") -> "⌨️"
        cat.contains("Package") -> "📦"; cat.contains("Diagnostics") -> "🩺"
        cat.contains("Networking") -> "🌐"; cat.contains("Cybersecurity") -> "🛡️"
        cat.contains("Ethical") -> "🎯"; cat.contains("Web") -> "🕸️"
        cat.contains("Penetration") -> "⚔️"; cat.contains("Forensics") -> "🔬"
        cat.contains("Python") -> "🐍"; cat.contains("Node") -> "🟢"
        cat.contains("Programming") -> "💻"; cat.contains("System") -> "🖥️"
        cat.contains("File") -> "🗂️"; cat.contains("Android") -> "📱"
        cat.contains("Root") -> "👑"; cat.contains("Privacy") -> "🔐"
        cat.contains("Automation") -> "🤖"; cat.contains("Server") -> "🏢"
        cat.contains("Database") -> "🗄️"; cat.contains("Developer") -> "🛠️"
        else -> "📘"
    }

    private fun topTools(): List<Tool> {
        val names = listOf("nmap","ping","curl","wget","git","python3","node","ssh","ls","grep",
            "chmod","sudo","apt","apk","pkg","tar","find","docker","kubectl","ansible","rsync",
            "vim","nano","tmux","jq","ffmpeg","sqlite3","nginx","ufw","htop","adb","termux")
        val out = mutableListOf<Tool>()
        for (n in names) ToolDb.tools.firstOrNull { it.name == n }?.let { out.add(it) }
        return out
    }

    private fun searchTools(q: String): List<Tool> {
        val words = q.split(" ").filter { it.isNotBlank() }
        return ToolDb.tools.map { t ->
            val hay = (t.name + " " + t.cat + " " + t.desc + " " + t.usage + " " + t.kw + " " +
                    t.errors + " " + t.install + " " + t.why + " " + Bangla.keywords(t)).lowercase()
            var score = 0
            if (t.name.lowercase() == q) score += 100
            if (t.name.lowercase().contains(q)) score += 50
            if (t.kw.lowercase().contains(q)) score += 30
            if (t.desc.lowercase().contains(q)) score += 20
            if (Bangla.keywords(t).contains(q)) score += 25
            for (w in words) if (hay.contains(w)) score += 5
            t to score
        }.filter { it.second > 0 }.sortedByDescending { it.second }.map { it.first }
    }

    private fun toolCard(t: Tool): LinearLayout {
        val c = cardBox()
        val title = if (t.root) "${t.name}  👑 root" else t.name
        c.addView(tv(title, 16f, neon, bold = true, mono = true))
        c.addView(tv(t.desc, 14f, textC))
        c.addView(tv("${catIcon(t.cat)} ${t.cat} • ${Bangla.catNameBn(t.cat)}", 12f, muted))
        c.addView(tv(t.usage, 12f, muted, mono = true))
        c.setOnClickListener { showTool(t) }
        return c
    }

    private fun showList(title: String, tools: List<Tool>) {
        screen = "list"
        body.removeAllViews()
        header(title, "${tools.size} guides • tap a tool")
        body.addView(ghostBtn("← Home") { showHome() })
        for (t in tools) body.addView(toolCard(t))
        content.scrollTo(0, 0)
        animateIn()
    }

    private fun showSaved(key: String, title: String) {
        val tools = setOf(key).mapNotNull { toolByKey(it) }.sortedBy { it.name }
        if (tools.isEmpty()) {
            screen = "list"; body.removeAllViews()
            header(title, "Nothing saved yet")
            body.addView(ghostBtn("← Home") { showHome() })
            body.addView(tv("Open any tool and tap ⭐ Favorite or 🔖 Bookmark. Saved offline on this phone.", 15f, muted))
            return
        }
        showList(title, tools)
    }

    private fun showRecent() {
        val raw = prefs.getString("recent", "") ?: ""
        val tools = raw.split("\n").filter { it.isNotBlank() }.mapNotNull { toolByKey(it) }
        if (tools.isEmpty()) {
            screen = "list"; body.removeAllViews()
            header("🕘 Recent", "Nothing viewed yet")
            body.addView(ghostBtn("← Home") { showHome() })
            body.addView(tv("Tools you open will appear here.", 15f, muted))
            return
        }
        showList("🕘 Recent", tools)
    }

    private fun section(title: String, text: String, copyable: Boolean = false, mono: Boolean = false) {
        val c = cardBox()
        c.addView(tv(title, 15f, gold, bold = true))
        c.addView(spacer(4))
        c.addView(tv(text, 14f, textC, mono = mono))
        if (copyable) {
            c.addView(spacer(6))
            c.addView(chipBtn("📋 Copy command") { copy(text) })
        }
        body.addView(c)
    }

    private fun showTool(t: Tool) {
        screen = "tool"
        val raw = prefs.getString("recent", "") ?: ""
        val recent = (listOf(keyOf(t)) + raw.split("\n").filter { it.isNotBlank() && it != keyOf(t) })
            .take(30).joinToString("\n")
        prefs.edit().putString("recent", recent).apply()

        body.removeAllViews()
        header(t.name, "${catIcon(t.cat)} ${t.cat}" + if (t.root) " • 👑 root may be required" else "")
        val actions = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        actions.addView(ghostBtn("← Back") { showHome() })
        actions.addView(chipBtn("⭐ Favorite") {
            val added = toggleIn("favorites", keyOf(t))
            Toast.makeText(this, if (added) "Added to Favorites ⭐" else "Removed from Favorites", Toast.LENGTH_SHORT).show()
        })
        actions.addView(chipBtn("🔖 Bookmark") {
            val added = toggleIn("bookmarks", keyOf(t))
            Toast.makeText(this, if (added) "Bookmarked 🔖" else "Bookmark removed", Toast.LENGTH_SHORT).show()
        })
        body.addView(actions)

        section("🇧🇩 বাংলায় সহজ ব্যাখ্যা (Bangla Guide)", Bangla.explain(t))
        section("1. What it does", t.desc)
        section("2. Why it is useful", t.why)
        section("3. Official website / repository", t.official)
        section("4. Installation", t.install, copyable = true, mono = true)
        section("5. Dependencies", if (t.pkg == "-") "None extra: part of base system / shell."
            else "Installed automatically by the package manager with ${t.pkg}. For pip/npm/gem tools, the language runtime (Python/Node/Ruby) must exist first.")
        section("6. Basic usage", t.usage, copyable = true, mono = true)
        section("7. Advanced usage", t.adv, copyable = true, mono = true)
        section("8. Parameter explanations", t.params, mono = true)
        section("9. Example output", t.output, mono = true)
        section("10. Root requirement", if (t.root)
            "👑 Root/sudo may be required for full features (raw network, kernel, system files). Never fake root; use real su/sudo only on your own device."
            else "No root needed for normal use.")
        section("11. Android / ARM64 compatibility",
            t.android + ".\nARM64: most distros ship arm64 builds; check package page if install fails.\n" +
            "Distro notes: Debian/Ubuntu/Kali use apt, Alpine uses apk, Termux uses pkg. Kali includes many security tools preinstalled; Ubuntu/Debian need install; PRoot cannot do kernel/raw-network features.")
        section("12. Common errors & troubleshooting", t.errors)
        section("13. Uninstallation", t.uninstall, copyable = true, mono = true)
        section("14. Related tools", t.related)
        section("15. Beginner tutorial & safe practice",
            "Step 1: Install using section 4.\nStep 2: Run the basic command in section 6 on a safe test target (your own file, localhost, or your own device/network).\n" +
            "Step 3: Change one option at a time and observe output.\nStep 4: Read '${t.usage.split(" ")[0]} --help' and the man page.\n" +
            "Safe practice: use a test folder, a local VM, localhost, or CTF/lab targets. Never test security tools on systems without permission.")
        content.scrollTo(0, 0)
        animateIn()
    }

    private fun showLessons() {
        screen = "lessons"
        body.removeAllViews()
        header("🎓 Learning System", "${Lessons.lessons.size} lessons • offline")
        body.addView(ghostBtn("← Home") { showHome() })
        val done = setOf("lessons_done")
        for (lesson in Lessons.lessons) {
            val c = cardBox()
            val mark = if (done.contains(lesson.title)) "✅ " else ""
            c.addView(tv(mark + lesson.title, 16f, neon, bold = true))
            c.addView(tv(lesson.level + " • tap to read", 13f, muted))
            c.addView(tv(Bangla.lessonSummary(lesson.title), 13f, textC))
            c.setOnClickListener { showLesson(lesson) }
            body.addView(c)
        }
        content.scrollTo(0, 0)
        animateIn()
    }

    private fun showLesson(lesson: Lesson) {
        screen = "lesson"
        body.removeAllViews()
        header(lesson.title, lesson.level)
        val actions = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        actions.addView(ghostBtn("← Lessons") { showLessons() })
        actions.addView(chipBtn("✅ Mark completed") {
            val s = setOf("lessons_done"); s.add(lesson.title)
            prefs.edit().putStringSet("lessons_done", s).apply()
            Toast.makeText(this, "Lesson completed ✅", Toast.LENGTH_SHORT).show()
        })
        body.addView(actions)
        section("🇧🇩 বাংলায় সারাংশ", Bangla.lessonSummary(lesson.title))
        val c = cardBox()
        c.addView(tv(lesson.body, 15f, textC, mono = false))
        body.addView(c)
        body.addView(chipBtn("📋 Copy lesson") { copy(lesson.body) })
        content.scrollTo(0, 0)
        animateIn()
    }

    private fun configCard(c: ConfigTpl): LinearLayout {
        val box = cardBox()
        box.addView(tv("⚙️ " + c.title, 16f, neon, bold = true))
        box.addView(tv(c.bangla, 14f, textC))
        box.addView(tv(c.path, 12f, muted, mono = true))
        box.setOnClickListener { runConfigInTerminal(c) }
        return box
    }

    private fun showConfigs() {
        screen = "configs"
        body.removeAllViews()
        header("⚙️ Config Templates", "${ConfigDb.configs.size} ready config • copy করে ব্যবহার করো")
        body.addView(ghostBtn("← Home") { showHome() })
        body.addView(tv("প্রতিটি config-এ বাংলায় ব্যাখ্যা আছে। Copy বাটনে পুরো config কপি হবে, Share দিয়ে পাঠাতেও পারবে।", 14f, muted))
        body.addView(spacer(8))
        for (c in ConfigDb.configs) body.addView(configCard(c))
        content.scrollTo(0, 0)
        animateIn()
    }

    private fun showConfig(c: ConfigTpl) {
        screen = "config"
        body.removeAllViews()
        header(c.title, c.path)
        val actions = LinearLayout(this).apply { orientation = LinearLayout.HORIZONTAL }
        actions.addView(ghostBtn("← Config") { showConfigs() })
        actions.addView(chipBtn("▶ Terminal-এ চালাও") { runConfigInTerminal(c) })
        actions.addView(chipBtn("📋 Copy config") { copy(c.body) })
        actions.addView(chipBtn("↗ Share") {
            val i = Intent(Intent.ACTION_SEND).apply {
                type = "text/plain"
                putExtra(Intent.EXTRA_SUBJECT, c.title + " (" + c.file + ")")
                putExtra(Intent.EXTRA_TEXT, c.body)
            }
            startActivity(Intent.createChooser(i, "Share config"))
        })
        body.addView(actions)
        section("🇧🇩 বাংলায় ব্যাখ্যা", c.bangla + "\n\nফাইল কোথায় রাখবে: " + c.path)
        section("⚙️ " + c.file, c.body, copyable = true, mono = true)
        content.scrollTo(0, 0)
        animateIn()
    }

    private fun runConfigInTerminal(c: ConfigTpl) {
        val safeName = c.file.replace(Regex("[^A-Za-z0-9._-]"), "_")
        val script = "mkdir -p ~/xeno-configs && cat > ~/xeno-configs/" + safeName + " <<'XENO_EOF'\n" +
            c.body + "\nXENO_EOF\necho 'Config saved: ~/xeno-configs/" + safeName + "'\necho 'Asol jayga: " + c.path + "'\ncat ~/xeno-configs/" + safeName
        try {
            val i = Intent("com.xeno.terminal.RUN").apply {
                setClassName("com.xeno.terminal", "com.xeno.terminal.MainActivity")
                putExtra("command", script)
                putExtra("xeno_command", script)
                addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
            }
            startActivity(i)
        } catch (e: Exception) {
            Toast.makeText(this, "XENO Terminal install koro age", Toast.LENGTH_LONG).show()
            showConfig(c)
        }
    }
}
