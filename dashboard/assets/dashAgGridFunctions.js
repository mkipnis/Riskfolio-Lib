
var dagfuncs = window.dashAgGridFunctions =
    window.dashAgGridFunctions || {};

dagfuncs.heatmapStyle = function (params) {

    if (params.value == null || isNaN(params.value)) {
        return {};
    }

    const maxAbs = 0.05; // +-5%

    const v = Math.max(-maxAbs, Math.min(maxAbs, params.value));

    const intensity = Math.abs(v)/maxAbs;

    if (v>0){
        return {
            backgroundColor: `rgba(0,180,0, ${intensity})`,
            color: "white"
        };
    }

    if (v < 0 ) {
        return {
            backgroundColor: `rgba(180,0,0, ${intensity})`,
            color: "white"
        }
    }

    return {
        backgroundColor: "$404040",
        color: "white"
    }

};
