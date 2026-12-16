-- Transforme « Chapitre 3 — Titre » en pastille « Chapitre 3 » + titre (style Premier Pas).
-- Le texte des chapitres n'est pas modifié.
function Header(h)
  if h.level ~= 1 then return nil end
  local txt = pandoc.utils.stringify(h.content)
  local num, reste = txt:match("^(Chapitre %d+)%s*[—–-]%s*(.+)$")
  if not num then return nil end
  -- retire les mots du début jusqu'au tiret
  local inl = h.content
  local i = 1
  while i <= #inl do
    local el = inl[i]
    if el.t == "Str" and (el.text == "—" or el.text == "–" or el.text == "-") then break end
    i = i + 1
  end
  local suite = {}
  for j = i + 2, #inl do table.insert(suite, inl[j]) end
  local res = { pandoc.Span({ pandoc.Str(num) }, { class = "numero" }), pandoc.Space() }
  for _, el in ipairs(suite) do table.insert(res, el) end
  h.content = res
  return h
end
