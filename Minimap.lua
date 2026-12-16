-- ThreatMeter: the minimap button (1.1.0). Click: ThreatMeter on or off, as /tm on
-- and /tm off; right-click: the page; drag: round the minimap, the angle saved.
-- AutoLazy's tray takes it in like any other minimap button.
local _, T = ...
local db = T.db
local RADIUS = 80 -- UNVERIFIED with a square minimap (Tweaks): there the tray holds it

local button = CreateFrame("Button", "ThreatMeter_Minimap", Minimap)

local function Place()
    local angle = math.rad(db.minimapAngle)
    button:ClearAllPoints()
    button:SetPoint("CENTER", Minimap, "CENTER", RADIUS * math.cos(angle), RADIUS * math.sin(angle))
end

-- While dragged only: the angle from the minimap's centre to the pointer.
local function Drag()
    local x, y = GetCursorPosition()
    local scale, cx, cy = Minimap:GetEffectiveScale(), Minimap:GetCenter()
    db.minimapAngle = math.floor(math.deg(math.atan2(y / scale - cy, x / scale - cx)) + 0.5)
    Place()
end

local function Tip()
    GameTooltip:SetOwner(button, "ANCHOR_LEFT")
    GameTooltip:SetText("ThreatMeter")
    GameTooltip:AddLine(db.enabled and "On" or "Off", 1, 0.62, 0.22)
    GameTooltip:AddLine("Click: on or off. Right-click: settings. Drag: move.", 1, 1, 1)
    GameTooltip:Show()
end

button:SetSize(32, 32)
button:SetFrameStrata("MEDIUM")
button:RegisterForClicks("LeftButtonUp", "RightButtonUp")
button:RegisterForDrag("LeftButton")
local icon = button:CreateTexture(nil, "BACKGROUND")
icon:SetSize(20, 20)
icon:SetPoint("CENTER", button, "CENTER", 0, 1)
icon:SetTexture("Interface\\AddOns\\ThreatMeter\\media\\ThreatMeter-Icon") -- four bars, the top one lit
local border = button:CreateTexture(nil, "OVERLAY")
border:SetSize(54, 54)
border:SetPoint("TOPLEFT", button, "TOPLEFT", 0, 0)
border:SetTexture("Interface\\Minimap\\MiniMap-TrackingBorder")
button:SetHighlightTexture("Interface\\Minimap\\UI-Minimap-ZoomButton-Highlight")
button:SetScript("OnClick", function(_, click)
    if click == "RightButton" then
        GameTooltip:Hide()
        T.OpenPage()
    else
        T.Switch(not db.enabled)
        Tip() -- the tooltip says the new state at once
    end
end)
button:SetScript("OnEnter", Tip)
button:SetScript("OnLeave", function() GameTooltip:Hide() end)
button:SetScript("OnDragStart", function(self) GameTooltip:Hide(); self:SetScript("OnUpdate", Drag) end)
button:SetScript("OnDragStop", function(self) self:SetScript("OnUpdate", nil) end)
button:SetScript("OnHide", function(self) self:SetScript("OnUpdate", nil) end)
Place()

-- The page's switch.
function T.MinimapButton() button:SetShown(db.minimap) end
T.MinimapButton()
