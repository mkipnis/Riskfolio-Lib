
var dagfuncs = window.dashAgGridFunctions =
    window.dashAgGridFunctions || {};

dagfuncs.heatmapStyle = function (params) {

    if (params.value == null || isNaN(params.value)) {
        return {};
    }

    // Clamp portfolio weights between 0 and 100%
    const v = Math.max(0, Math.min(1, params.value));

    // Dark blue -> Teal -> Green
    const stops = [
        { p: 0.0, c: [35, 45, 65] },
        { p: 0.5, c: [25, 105, 115] },
        { p: 1.0, c: [45, 150, 110] }
    ];

    let c1, c2;

    if (v <= 0.5) {
        c1 = stops[0];
        c2 = stops[1];
    } else {
        c1 = stops[1];
        c2 = stops[2];
    }

    const t = (v - c1.p) / (c2.p - c1.p);

    const r = Math.round(c1.c[0] + t * (c2.c[0] - c1.c[0]));
    const g = Math.round(c1.c[1] + t * (c2.c[1] - c1.c[1]));
    const b = Math.round(c1.c[2] + t * (c2.c[2] - c1.c[2]));

    return {
        backgroundColor: `rgb(${r}, ${g}, ${b})`,
        color: "#FFFFFF",
        fontWeight: v >= 0.5 ? "600" : "400",
        textAlign: "right",
        borderBottom: "1px solid rgba(255,255,255,0.08)"
    };
};
