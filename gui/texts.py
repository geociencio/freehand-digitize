"""Translatable user-facing strings for the plugin.

All strings use the ``FreehandDigitize`` translation context so a single
catalog covers the toolbar, map tool, feature creator and warnings. The source
language is English; Spanish and the other locales are provided by the catalogs
in ``i18n/``.

The literals stay inside ``QCoreApplication.translate`` calls so ``pylupdate6``
can extract them; do not replace them with variables.
"""

from __future__ import annotations

from qgis.PyQt.QtCore import QCoreApplication


def action_text() -> str:
    """Return the toolbar/menu action text.

    Returns:
        The toolbar/menu action text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Freehand digitize")


def action_tooltip() -> str:
    """Return the action tooltip.

    Returns:
        The action tooltip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "Add — Drag with the left mouse button to draw a line or polygon on the "
        "active layer.\nHold Ctrl to snap the first and last vertex; Esc cancels "
        "the stroke.",
    )


def tolerance_tooltip() -> str:
    """Return the projection-aware tolerance tooltip.

    Returns:
        The projection-aware tolerance tooltip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "Tolerance — Simplification tolerance in layer units (0 = no "
        "simplification).\nDisabled for geographic CRS, where simplification "
        "always uses 0.",
    )


def tolerance_tooltip_geographic() -> str:
    """Return the tooltip shown for geographic layers.

    Returns:
        The tooltip shown for geographic layers.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "Tolerance — The active layer uses a geographic CRS: the tolerance is "
        "ignored and simplification uses 0.",
    )


def edit_command_text() -> str:
    """Return the undo-stack label for a created feature.

    Returns:
        The undo-stack label for a created feature.
    """
    return QCoreApplication.translate("FreehandDigitize", "Freehand Digitize: add feature")


def reshape_action_text() -> str:
    """Return the reshape action text.

    Returns:
        The reshape action text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Reshape feature")


def reshape_action_tooltip() -> str:
    """Return the reshape action tooltip.

    Returns:
        The reshape action tooltip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "Reshape — Draw a stroke crossing the geometry you want to reshape. If "
        "there is a selection, only the selected features are reshaped.",
    )


def reshape_edit_command_text() -> str:
    """Return the undo-stack label for a reshape operation.

    Returns:
        The undo-stack label for a reshape operation.
    """
    return QCoreApplication.translate("FreehandDigitize", "Freehand Digitize: reshape feature(s)")


def no_feature_under_stroke_text() -> str:
    """Return the warning shown when the stroke crosses no feature.

    Returns:
        The warning shown when the stroke crosses no feature.
    """
    return QCoreApplication.translate("FreehandDigitize", "The stroke does not cross any feature.")


def no_reshape_happened_text() -> str:
    """Return the warning shown when candidates could not be reshaped.

    Returns:
        The warning shown when candidates could not be reshaped.
    """
    return QCoreApplication.translate("FreehandDigitize", "The stroke did not reshape any feature.")


def invalid_reshaped_geometry_text() -> str:
    """Return the warning shown when the reshaped geometry is invalid.

    Returns:
        The warning shown when the reshaped geometry is invalid.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "The reshaped geometry is not valid; nothing was changed."
    )


def reshape_rejected_text(name: str) -> str:
    """Return the warning shown when the provider rejects a reshape.

    Args:
        name: Name of the layer that rejected the reshape.

    Returns:
        The warning shown when the provider rejects a reshape.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "Layer “{name}” rejected the reshape."
    ).format(name=name)


def reshaped_count_text(count: int) -> str:
    """Return the information message shown after a successful reshape.

    Args:
        count: Number of features reshaped.

    Returns:
        The information message shown after a successful reshape.
    """
    return QCoreApplication.translate("FreehandDigitize", "{count} feature(s) reshaped.").format(
        count=count
    )


def edit_mode_required_text(name: str) -> str:
    """Return the warning shown when the layer is not in edit mode.

    Args:
        name: Name of the layer that must be edited.

    Returns:
        The warning shown when the layer is not in edit mode.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "Start editing layer “{name}” before drawing."
    ).format(name=name)


def sampling_action_text() -> str:
    """Return the sampling-settings action text.

    Returns:
        The sampling-settings action text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Sampling settings")


def sampling_action_tooltip() -> str:
    """Return the sampling-settings action tooltip.

    Returns:
        The sampling-settings action tooltip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "Sampling — Choose the unit and the minimum distance between stroke vertices.",
    )


def sampling_dialog_title() -> str:
    """Return the sampling dialog title.

    Returns:
        The sampling dialog title.
    """
    return QCoreApplication.translate("FreehandDigitize", "Sampling settings")


def sampling_unit_label() -> str:
    """Return the sampling-unit field label.

    Returns:
        The sampling-unit field label.
    """
    return QCoreApplication.translate("FreehandDigitize", "Sampling unit:")


def sampling_pixels_text() -> str:
    """Return the pixels unit label.

    Returns:
        The pixels unit label.
    """
    return QCoreApplication.translate("FreehandDigitize", "Pixels")


def sampling_layer_units_text() -> str:
    """Return the layer-units unit label.

    Returns:
        The layer-units unit label.
    """
    return QCoreApplication.translate("FreehandDigitize", "Layer units")


def sampling_distance_label() -> str:
    """Return the minimum-distance field label.

    Returns:
        The minimum-distance field label.
    """
    return QCoreApplication.translate("FreehandDigitize", "Minimum distance:")


def sampling_distance_tooltip() -> str:
    """Return the minimum-distance tooltip.

    Returns:
        The minimum-distance tooltip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "Minimum distance between stroke vertices."
    )


def sampling_help_text() -> str:
    """Return the general sampling explanation.

    Returns:
        The general sampling explanation.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "Pixels: independent of CRS and zoom. Layer units: depends on the CRS.",
    )


def sampling_geographic_warning_text() -> str:
    """Return the geographic-CRS warning.

    Returns:
        The geographic-CRS warning.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "The active layer uses a geographic CRS. In layer units the distance is "
        "measured in degrees; one degree of longitude is not a constant length "
        "(it depends on latitude). Use pixels for a uniform on-screen density.",
    )


def sampling_ok_text() -> str:
    """Return the dialog OK button text.

    Returns:
        The dialog OK button text.
    """
    return QCoreApplication.translate("FreehandDigitize", "OK")


def sampling_cancel_text() -> str:
    """Return the dialog Cancel button text.

    Returns:
        The dialog Cancel button text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Cancel")


def sampling_reset_text() -> str:
    """Return the dialog Reset button text.

    Returns:
        The dialog Reset button text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Reset")


def difference_action_text() -> str:
    """Return the feature-difference action text.

    Returns:
        The feature-difference action text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Feature difference")


def difference_action_tooltip() -> str:
    """Return the feature-difference action tooltip.

    Returns:
        The feature-difference action tooltip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "Difference/cut — Subtract one feature from another. With two selected "
        "features the dialog opens; otherwise click the target and then the "
        "cutter.",
    )


def difference_dialog_title() -> str:
    """Return the difference dialog title.

    Returns:
        The difference dialog title.
    """
    return QCoreApplication.translate("FreehandDigitize", "Feature difference")


def difference_target_label() -> str:
    """Return the target-feature field label.

    Returns:
        The target-feature field label.
    """
    return QCoreApplication.translate("FreehandDigitize", "Target feature:")


def difference_cutter_label() -> str:
    """Return the cutter-feature field label.

    Returns:
        The cutter-feature field label.
    """
    return QCoreApplication.translate("FreehandDigitize", "Cutter feature:")


def difference_help_text() -> str:
    """Return the difference dialog explanation.

    Returns:
        The difference dialog explanation.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "The target feature is updated; the cutter is not modified.",
    )


def difference_pick_target_text() -> str:
    """Return the first pick-tool instruction.

    Returns:
        The first pick-tool instruction.
    """
    return QCoreApplication.translate("FreehandDigitize", "Click the target feature.")


def difference_pick_cutter_text() -> str:
    """Return the second pick-tool instruction.

    Returns:
        The second pick-tool instruction.
    """
    return QCoreApplication.translate("FreehandDigitize", "Click the cutter feature.")


def difference_same_feature_text() -> str:
    """Return the warning for picking the same feature twice.

    Returns:
        The warning for picking the same feature twice.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "The cutter feature must be different from the target."
    )


def difference_empty_text() -> str:
    """Return the warning for an empty difference.

    Returns:
        The warning for an empty difference.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "The difference is empty; the feature was not changed."
    )


def difference_invalid_text() -> str:
    """Return the warning for an invalid difference.

    Returns:
        The warning for an invalid difference.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "The resulting geometry is not valid; the feature was not changed.",
    )


def difference_no_overlap_text() -> str:
    """Return the warning for a cutter that does not intersect the target.

    Returns:
        The warning for a cutter that does not intersect the target.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "The cutter does not intersect the target; the feature was not changed.",
    )


def difference_rejected_text(name: str) -> str:
    """Return the warning for a provider-rejected difference.

    Args:
        name: Name of the layer that rejected the difference.

    Returns:
        The warning for a provider-rejected difference.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "Layer “{name}” rejected the difference."
    ).format(name=name)


def difference_edit_command_text() -> str:
    """Return the undo-stack label for a difference operation.

    Returns:
        The undo-stack label for a difference operation.
    """
    return QCoreApplication.translate("FreehandDigitize", "Freehand Digitize: feature difference")


def difference_apply_text() -> str:
    """Return the difference dialog Apply button text.

    Returns:
        The difference dialog Apply button text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Apply")


def difference_applied_text() -> str:
    """Return the information message after a successful difference.

    Returns:
        The information message after a successful difference.
    """
    return QCoreApplication.translate("FreehandDigitize", "Difference applied.")


def clip_action_text() -> str:
    """Return the clip action text.

    Returns:
        The clip action text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Clip feature")


def clip_action_tooltip() -> str:
    """Return the clip action tooltip.

    Returns:
        The clip action tooltip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "Clip — Keep only the part of the target that intersects the cutter. The "
        "target is updated; the cutter is not modified.",
    )


def clip_dialog_title() -> str:
    """Return the clip dialog title.

    Returns:
        The clip dialog title.
    """
    return QCoreApplication.translate("FreehandDigitize", "Clip feature")


def clip_edit_command_text() -> str:
    """Return the undo-stack label for a clip operation.

    Returns:
        The undo-stack label for a clip operation.
    """
    return QCoreApplication.translate("FreehandDigitize", "Freehand Digitize: clip feature")


def clip_applied_text() -> str:
    """Return the information message after a successful clip.

    Returns:
        The information message after a successful clip.
    """
    return QCoreApplication.translate("FreehandDigitize", "Clip applied.")


def clip_empty_text() -> str:
    """Return the warning for an empty clip result.

    Returns:
        The warning for an empty clip result.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "The clipped geometry is empty; the feature was not changed."
    )


def clip_rejected_text(name: str) -> str:
    """Return the warning for a provider-rejected clip.

    Args:
        name: Name of the layer that rejected the clip.

    Returns:
        The warning for a provider-rejected clip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "Layer “{name}” rejected the clip."
    ).format(name=name)


def clip_type_text() -> str:
    """Return the warning for an incompatible clip geometry type.

    Returns:
        The warning for an incompatible clip geometry type.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "The clipped geometry type is not compatible with the layer.",
    )


def split_action_text() -> str:
    """Return the split action text.

    Returns:
        The split action text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Split feature")


def split_action_tooltip() -> str:
    """Return the split action tooltip.

    Returns:
        The split action tooltip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "Split — Draw a stroke across the selected feature to split it.",
    )


def split_select_one_text() -> str:
    """Return the warning shown without exactly one selected feature.

    Returns:
        The warning shown without exactly one selected feature.
    """
    return QCoreApplication.translate("FreehandDigitize", "Select exactly one feature to split.")


def split_no_result_text() -> str:
    """Return the warning shown when the stroke cannot split the feature.

    Returns:
        The warning shown when the stroke cannot split the feature.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "The stroke did not split the selected feature."
    )


def split_edit_command_text() -> str:
    """Return the undo-stack label for a split operation.

    Returns:
        The undo-stack label for a split operation.
    """
    return QCoreApplication.translate("FreehandDigitize", "Freehand Digitize: split feature")


def split_applied_text() -> str:
    """Return the information message after a successful split.

    Returns:
        The information message after a successful split.
    """
    return QCoreApplication.translate("FreehandDigitize", "Feature split.")


def help_action_text() -> str:
    """Return the help action text.

    Returns:
        The help action text.
    """
    return QCoreApplication.translate("FreehandDigitize", "Freehand Digitize user guide")


def help_action_tooltip() -> str:
    """Return the help action tooltip.

    Returns:
        The help action tooltip.
    """
    return QCoreApplication.translate(
        "FreehandDigitize", "Help/user guide — Open the offline user guide in your browser."
    )


def help_fallback_text() -> str:
    """Return the warning shown when the offline guide is missing.

    Returns:
        The warning shown when the offline guide is missing.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "The offline guide was not found; the online guide was opened instead.",
    )


def layer_gone_text() -> str:
    """Return the warning used when the layer was deleted.

    Returns:
        The warning used when the layer was deleted.
    """
    return QCoreApplication.translate(
        "FreehandDigitize",
        "The layer is no longer available; the operation was cancelled.",
    )
