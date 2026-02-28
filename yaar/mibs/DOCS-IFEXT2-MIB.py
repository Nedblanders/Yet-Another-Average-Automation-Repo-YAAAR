# SNMP MIB module (DOCS-IFEXT2-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOCS-IFEXT2-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:26:37 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(clabProjDocsis,) = mibBuilder.importSymbols(
    "CLAB-DEF-MIB",
    "clabProjDocsis")

(TenthdB,
 TenthdBmV,
 docsIfCmtsCmStatusIndex) = mibBuilder.importSymbols(
    "DOCS-IF-MIB",
    "TenthdB",
    "TenthdBmV",
    "docsIfCmtsCmStatusIndex")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

docsIfExt2Mib = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5)
)
if mibBuilder.loadTexts:
    docsIfExt2Mib.setRevisions(
        ("2004-06-23 17:00",
         "2004-11-10 17:00")
    )
if mibBuilder.loadTexts:
    docsIfExt2Mib.setLastUpdated("200411101700Z")
if mibBuilder.loadTexts:
    docsIfExt2Mib.setOrganization("Cable Television Laboratories, Inc")
if mibBuilder.loadTexts:
    docsIfExt2Mib.setContactInfo(" Postal: Cable Television Laboratories, Inc. 400 Centennial Parkway Louisville, Colorado 80027-1266 U.S.A. Phone: +1 303-661-9100 Fax: +1 303-661-9199 E-mail: mibs@cablelabs.com")
if mibBuilder.loadTexts:
    docsIfExt2Mib.setDescription("This MIB module contains the management objects that enhance DOCSIS 2.0 feature set. It includes SCDMA capability of limiting the number of codes assigned to a CM over the total active codes, referred as Maximum Scheduled Codes (MSC).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_DocsIfExt2Notifications_ObjectIdentity = ObjectIdentity
docsIfExt2Notifications = _DocsIfExt2Notifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 0)
)
_DocsIfExt2MibObjects_ObjectIdentity = ObjectIdentity
docsIfExt2MibObjects = _DocsIfExt2MibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1)
)
_DocsIfExt2BaseObjects_ObjectIdentity = ObjectIdentity
docsIfExt2BaseObjects = _DocsIfExt2BaseObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 1)
)
_DocsIfExt2CmObjects_ObjectIdentity = ObjectIdentity
docsIfExt2CmObjects = _DocsIfExt2CmObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2)
)
_DocsIfExt2CmMscStatusTable_Object = MibTable
docsIfExt2CmMscStatusTable = _DocsIfExt2CmMscStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2, 1)
)
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusTable.setDescription("This table extends the docsIfCmStatusTable to report the CM MSC status.")
_DocsIfExt2CmMscStatusEntry_Object = MibTableRow
docsIfExt2CmMscStatusEntry = _DocsIfExt2CmMscStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2, 1, 1)
)
docsIfExt2CmMscStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusEntry.setDescription("As an extension of docsIdCmStatusTable this table has entries for each ifEntry with an ifType of docsCableMaclayer(127) This entry is instantiated by the CM only if the CM is currently in SCDMA mode.")


class _DocsIfExt2CmMscStatusState_Type(Integer32):
    """Custom type docsIfExt2CmMscStatusState based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("channelEnabled", 1),
          ("channelDisabled", 2),
          ("active", 3),
          ("inactive", 4),
          ("unknown", 5))
    )


_DocsIfExt2CmMscStatusState_Type.__name__ = "Integer32"
_DocsIfExt2CmMscStatusState_Object = MibTableColumn
docsIfExt2CmMscStatusState = _DocsIfExt2CmMscStatusState_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2, 1, 1, 1),
    _DocsIfExt2CmMscStatusState_Type()
)
docsIfExt2CmMscStatusState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusState.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusState.setDescription("Indicates the current state of the Maximum Scheduled Codes feature on the CM. channelEnabled(1) S-CDMA Maximum Scheduled Codes is enabled in the UCD TLV-17. channelDisabled(2) S-CDMA Maximum Scheduled Codes is disabled in the UCD TLV-17 or a UCD has been received that does not contain that TLV. Active(3) The CM has received a Ranging Response that contains a non-zero TLV-10 and therefore has MSC activated. This state overrides the channelEnabled(1) state. Inactive(4) The CM has received a Ranging Response that does not contain TLV-10 or has it set to 0. This state overrides the channelEnabled(1) state. Unknown(5) CM has not yet received a UCD to determine if MSC is enabled or disabled on that channel.")


class _DocsIfExt2CmMscStatusPowerShortfall_Type(TenthdB):
    """Custom type docsIfExt2CmMscStatusPowerShortfall based on TenthdB"""
    defaultValue = 0


_DocsIfExt2CmMscStatusPowerShortfall_Type.__name__ = "TenthdB"
_DocsIfExt2CmMscStatusPowerShortfall_Object = MibTableColumn
docsIfExt2CmMscStatusPowerShortfall = _DocsIfExt2CmMscStatusPowerShortfall_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2, 1, 1, 2),
    _DocsIfExt2CmMscStatusPowerShortfall_Type()
)
docsIfExt2CmMscStatusPowerShortfall.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusPowerShortfall.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusPowerShortfall.setUnits("TenthdB")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusPowerShortfall.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 8.3.5")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusPowerShortfall.setDescription("Indicates the Power Shortfall at the CM, in units of tenth dB. The value is provided by the CM and is sent in the RNG-REQ message. It is internally calculated in units of quarter dB and is rounded upward for this MIB object to the nearest tenth dB. A value of zero indicates that the CM has no power shortfall.")


class _DocsIfExt2CmMscStatusCodeRatio_Type(Unsigned32):
    """Custom type docsIfExt2CmMscStatusCodeRatio based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 2),
        ValueRangeConstraint(8, 8),
        ValueRangeConstraint(16, 16),
        ValueRangeConstraint(32, 32),
    )


_DocsIfExt2CmMscStatusCodeRatio_Type.__name__ = "Unsigned32"
_DocsIfExt2CmMscStatusCodeRatio_Object = MibTableColumn
docsIfExt2CmMscStatusCodeRatio = _DocsIfExt2CmMscStatusCodeRatio_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2, 1, 1, 3),
    _DocsIfExt2CmMscStatusCodeRatio_Type()
)
docsIfExt2CmMscStatusCodeRatio.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusCodeRatio.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusCodeRatio.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 8.3.5")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusCodeRatio.setDescription("Indicates the maximum ratio of number of active codes to Maximum Scheduled Codes that the CM can support, as reported in the Ranging Request.")


class _DocsIfExt2CmMscStatusMaximumScheduledCodes_Type(Unsigned32):
    """Custom type docsIfExt2CmMscStatusMaximumScheduledCodes based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(4, 128),
    )


_DocsIfExt2CmMscStatusMaximumScheduledCodes_Type.__name__ = "Unsigned32"
_DocsIfExt2CmMscStatusMaximumScheduledCodes_Object = MibTableColumn
docsIfExt2CmMscStatusMaximumScheduledCodes = _DocsIfExt2CmMscStatusMaximumScheduledCodes_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2, 1, 1, 4),
    _DocsIfExt2CmMscStatusMaximumScheduledCodes_Type()
)
docsIfExt2CmMscStatusMaximumScheduledCodes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusMaximumScheduledCodes.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusMaximumScheduledCodes.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 8.3.6")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusMaximumScheduledCodes.setDescription("Indicates the Maximum Scheduled Codes in use by the CM. The value is provided by the CMTS through a TLV value in the RNG-RSP message. Note that not all values from 4..128 are valid. A value of zero when docsIfExt2CmMscStatusSate is active(3) indicates there is no maximum scheduled codes value. This object should remain at zero when docsIfExt2CmMscStatusState is not active(3).")


class _DocsIfExt2CmMscStatusPowerHeadroom_Type(TenthdB):
    """Custom type docsIfExt2CmMscStatusPowerHeadroom based on TenthdB"""
    defaultValue = 0


_DocsIfExt2CmMscStatusPowerHeadroom_Type.__name__ = "TenthdB"
_DocsIfExt2CmMscStatusPowerHeadroom_Object = MibTableColumn
docsIfExt2CmMscStatusPowerHeadroom = _DocsIfExt2CmMscStatusPowerHeadroom_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2, 1, 1, 5),
    _DocsIfExt2CmMscStatusPowerHeadroom_Type()
)
docsIfExt2CmMscStatusPowerHeadroom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusPowerHeadroom.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusPowerHeadroom.setUnits("TenthdB")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusPowerHeadroom.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 8.3.6")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusPowerHeadroom.setDescription("Indicates the Maximum Scheduled Codes Power Headroom in use by the CM, in units of tenth dB. The value is provided by the CMTS in units of quarter dB through TLV-11 in the RNG-RSP message and is rounded upward for this MIB object to the nearest tenth dB. A value of zero indicates the CMTS provided no Power Headroom. This object should remain at zero when docsIfExt2CmMscStatusState is not active(3).")
_DocsIfExt2CmMscStatusEffectivePower_Type = TenthdBmV
_DocsIfExt2CmMscStatusEffectivePower_Object = MibTableColumn
docsIfExt2CmMscStatusEffectivePower = _DocsIfExt2CmMscStatusEffectivePower_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2, 1, 1, 6),
    _DocsIfExt2CmMscStatusEffectivePower_Type()
)
docsIfExt2CmMscStatusEffectivePower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusEffectivePower.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusEffectivePower.setUnits("TenthdBmV")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusEffectivePower.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 6.2.18.2.2")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusEffectivePower.setDescription("Indicates the Effective Transmit Power of the CM. This is the power that would result hypothetically if, in a spreader-on frame, the CM were to transmit on all active codes with 64QAM modulation. This object should be equal to docsIfCmStatusTxPower when docsIfExt2CmMscStatusState is not active(3).")


class _DocsIfExt2CmMscStatusIUC2Control_Type(Integer32):
    """Custom type docsIfExt2CmMscStatusIUC2Control based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noIUC2", 1),
          ("limitedIUC2", 2),
          ("freeIUC2", 3))
    )


_DocsIfExt2CmMscStatusIUC2Control_Type.__name__ = "Integer32"
_DocsIfExt2CmMscStatusIUC2Control_Object = MibTableColumn
docsIfExt2CmMscStatusIUC2Control = _DocsIfExt2CmMscStatusIUC2Control_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 2, 1, 1, 7),
    _DocsIfExt2CmMscStatusIUC2Control_Type()
)
docsIfExt2CmMscStatusIUC2Control.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusIUC2Control.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusIUC2Control.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 6.2.11.6")
if mibBuilder.loadTexts:
    docsIfExt2CmMscStatusIUC2Control.setDescription("The CM usage of IUC2 when MSC is enabled: noIUC2(1): CM usage of IUC2 is prohibited limitedIUC2(2): CM is allowed to use IUC2 as long as the CM does not exceed MSC freeIUC2(3): CM is allowed to use IUC2 without regard for MSC. With limitedIUC2(2), there may be cases where a CM cannot ensure that the use of IUC2 would not exceed MSC. In these cases, the CM MUST NOT use IUC2.")
_DocsIfExt2CmtsObjects_ObjectIdentity = ObjectIdentity
docsIfExt2CmtsObjects = _DocsIfExt2CmtsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3)
)


class _DocsIfExt2CmtsMscGlobalEnable_Type(TruthValue):
    """Custom type docsIfExt2CmtsMscGlobalEnable based on TruthValue"""
    defaultValue = 2


_DocsIfExt2CmtsMscGlobalEnable_Type.__name__ = "TruthValue"
_DocsIfExt2CmtsMscGlobalEnable_Object = MibScalar
docsIfExt2CmtsMscGlobalEnable = _DocsIfExt2CmtsMscGlobalEnable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 1),
    _DocsIfExt2CmtsMscGlobalEnable_Type()
)
docsIfExt2CmtsMscGlobalEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfExt2CmtsMscGlobalEnable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsMscGlobalEnable.setDescription("Indicates the global state of the Maximum Scheduled Code feature on the CMTS. The value true(1) indicates that this feature can be enabled on individual logical channels on the CMTS. The value false(2) indicates that the feature is not in operations on the CMTS. Note that the MIB object docsIfExt2CmtsUpChannelMscState exists to enable or disable Maximum Scheduled Codes on a per logical channel basis.")
_DocsIfExt2CmtsCmMscStatusTable_Object = MibTable
docsIfExt2CmtsCmMscStatusTable = _DocsIfExt2CmtsCmMscStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 2)
)
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusTable.setDescription("This table extends the docsIfCmtsCmStatusTable to report CM MSC status.")
_DocsIfExt2CmtsCmMscStatusEntry_Object = MibTableRow
docsIfExt2CmtsCmMscStatusEntry = _DocsIfExt2CmtsCmMscStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 2, 1)
)
docsIfExt2CmtsCmMscStatusEntry.setIndexNames(
    (0, "DOCS-IF-MIB", "docsIfCmtsCmStatusIndex"),
)
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusEntry.setDescription("An entry for MSC CM status report. Only CMs allocated to SCDMA upstream channels are included in this table.")


class _DocsIfExt2CmtsCmMscStatusPowerShortfall_Type(TenthdB):
    """Custom type docsIfExt2CmtsCmMscStatusPowerShortfall based on TenthdB"""
    defaultValue = 0


_DocsIfExt2CmtsCmMscStatusPowerShortfall_Type.__name__ = "TenthdB"
_DocsIfExt2CmtsCmMscStatusPowerShortfall_Object = MibTableColumn
docsIfExt2CmtsCmMscStatusPowerShortfall = _DocsIfExt2CmtsCmMscStatusPowerShortfall_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 2, 1, 1),
    _DocsIfExt2CmtsCmMscStatusPowerShortfall_Type()
)
docsIfExt2CmtsCmMscStatusPowerShortfall.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusPowerShortfall.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusPowerShortfall.setUnits("TenthdB")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusPowerShortfall.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 8.3.5")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusPowerShortfall.setDescription("Indicates the Power Shortfall at the CM, in units of tenth dB. The value is provided by the CM and is sent in the RNG-REQ message. It is internally calculated in units of quarter dB and is rounded upward for this MIB object to the nearest tenth dB. A value of zero indicates that the CM has no power shortfall.")


class _DocsIfExt2CmtsCmMscStatusCodeRatio_Type(Unsigned32):
    """Custom type docsIfExt2CmtsCmMscStatusCodeRatio based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 2),
        ValueRangeConstraint(8, 8),
        ValueRangeConstraint(16, 16),
        ValueRangeConstraint(32, 32),
    )


_DocsIfExt2CmtsCmMscStatusCodeRatio_Type.__name__ = "Unsigned32"
_DocsIfExt2CmtsCmMscStatusCodeRatio_Object = MibTableColumn
docsIfExt2CmtsCmMscStatusCodeRatio = _DocsIfExt2CmtsCmMscStatusCodeRatio_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 2, 1, 2),
    _DocsIfExt2CmtsCmMscStatusCodeRatio_Type()
)
docsIfExt2CmtsCmMscStatusCodeRatio.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusCodeRatio.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusCodeRatio.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 8.3.5")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusCodeRatio.setDescription("Indicates the maximum ratio of number of active codes to Maximum Scheduled Codes that the CM reported in the Ranging Request.")


class _DocsIfExt2CmtsCmMscStatusMaximumScheduledCodes_Type(Unsigned32):
    """Custom type docsIfExt2CmtsCmMscStatusMaximumScheduledCodes based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(4, 128),
    )


_DocsIfExt2CmtsCmMscStatusMaximumScheduledCodes_Type.__name__ = "Unsigned32"
_DocsIfExt2CmtsCmMscStatusMaximumScheduledCodes_Object = MibTableColumn
docsIfExt2CmtsCmMscStatusMaximumScheduledCodes = _DocsIfExt2CmtsCmMscStatusMaximumScheduledCodes_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 2, 1, 3),
    _DocsIfExt2CmtsCmMscStatusMaximumScheduledCodes_Type()
)
docsIfExt2CmtsCmMscStatusMaximumScheduledCodes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusMaximumScheduledCodes.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusMaximumScheduledCodes.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 8.3.6")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusMaximumScheduledCodes.setDescription("Indicates the Maximum Scheduled Codes value in use by the CM. The value is provided by the CMTS through a TLV in the RNG-RSP message. Note that not all values from 4..128 are valid. A value of zero indicates there is no Maximum Scheduled Codes, or that the CM does not support the Maximum Scheduled Codes feature.")


class _DocsIfExt2CmtsCmMscStatusPowerHeadroom_Type(TenthdB):
    """Custom type docsIfExt2CmtsCmMscStatusPowerHeadroom based on TenthdB"""
    defaultValue = 0


_DocsIfExt2CmtsCmMscStatusPowerHeadroom_Type.__name__ = "TenthdB"
_DocsIfExt2CmtsCmMscStatusPowerHeadroom_Object = MibTableColumn
docsIfExt2CmtsCmMscStatusPowerHeadroom = _DocsIfExt2CmtsCmMscStatusPowerHeadroom_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 2, 1, 4),
    _DocsIfExt2CmtsCmMscStatusPowerHeadroom_Type()
)
docsIfExt2CmtsCmMscStatusPowerHeadroom.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusPowerHeadroom.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusPowerHeadroom.setUnits("TenthdB")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusPowerHeadroom.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 8.3.6")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusPowerHeadroom.setDescription("Indicates the Maximum Scheduled Codes Power Headroom in use by the CM, in units of tenth dB. The value is provided by the CMTS in units of quarter dB through a TLV value in the RNG-RSP message and is rounded upward for this MIB object to the nearest tenth dB. A value of zero indicates the CMTS provided no Power Headroom.")
_DocsIfExt2CmtsCmMscStatusMeasuredSNR_Type = TenthdB
_DocsIfExt2CmtsCmMscStatusMeasuredSNR_Object = MibTableColumn
docsIfExt2CmtsCmMscStatusMeasuredSNR = _DocsIfExt2CmtsCmMscStatusMeasuredSNR_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 2, 1, 5),
    _DocsIfExt2CmtsCmMscStatusMeasuredSNR_Type()
)
docsIfExt2CmtsCmMscStatusMeasuredSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusMeasuredSNR.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusMeasuredSNR.setUnits("TenthdB")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusMeasuredSNR.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 6.2.18.2.2")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusMeasuredSNR.setDescription("The signal to noise ratio perceived for this cable modem on the upstream logical channel as of the last station maintenance.")
_DocsIfExt2CmtsCmMscStatusEffectiveSNR_Type = TenthdB
_DocsIfExt2CmtsCmMscStatusEffectiveSNR_Object = MibTableColumn
docsIfExt2CmtsCmMscStatusEffectiveSNR = _DocsIfExt2CmtsCmMscStatusEffectiveSNR_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 2, 1, 6),
    _DocsIfExt2CmtsCmMscStatusEffectiveSNR_Type()
)
docsIfExt2CmtsCmMscStatusEffectiveSNR.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusEffectiveSNR.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusEffectiveSNR.setUnits("TenthdB")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusEffectiveSNR.setReference("Data-Over-Cable Service Interface Specifications: Radio Frequency Interface Specification Section 6.2.18.2.2")
if mibBuilder.loadTexts:
    docsIfExt2CmtsCmMscStatusEffectiveSNR.setDescription("The signal to noise ratio estimated for this cable modem on the upstream logical channel, referenced to 64QAM modulation. It is defined as the measured SNR at the last station maintenance, minus the CM power shortfall, plus the Power Headroom, minus the constellation gain of the station maintenance burst. Note that the value of the object docsIfCmtsCmStatusSignalNoise will be identical to the value of this object when Maximum Scheduled Codes is enabled.")
_DocsIfExt2CmtsUpChannelMscTable_Object = MibTable
docsIfExt2CmtsUpChannelMscTable = _DocsIfExt2CmtsUpChannelMscTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 3)
)
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMscTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMscTable.setDescription("This table extends the docsIfUpstreamChannelTable to report CM MSC status.")
_DocsIfExt2CmtsUpChannelMscEntry_Object = MibTableRow
docsIfExt2CmtsUpChannelMscEntry = _DocsIfExt2CmtsUpChannelMscEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 3, 1)
)
docsIfExt2CmtsUpChannelMscEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMscEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMscEntry.setDescription("An entry for MSC upstream status report. Only SCDMA logical upstream channels (i.e., ifType=docsCableUpstreamChannel(205) and docsIfUpChannelType=scdma(3)) are included in this table.")


class _DocsIfExt2CmtsUpChannelMscState_Type(Integer32):
    """Custom type docsIfExt2CmtsUpChannelMscState based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("channelEnabled", 1),
          ("channelDisabled", 2),
          ("dormant", 3))
    )


_DocsIfExt2CmtsUpChannelMscState_Type.__name__ = "Integer32"
_DocsIfExt2CmtsUpChannelMscState_Object = MibTableColumn
docsIfExt2CmtsUpChannelMscState = _DocsIfExt2CmtsUpChannelMscState_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 3, 1, 1),
    _DocsIfExt2CmtsUpChannelMscState_Type()
)
docsIfExt2CmtsUpChannelMscState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMscState.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMscState.setDescription("Indicates the state of the Maximum Scheduled Codes feature for an individual logical channel on the CMTS. The state will transition automatically from dormant(5) to ChannelEnabled(1) and vice-versa when the feature is globally enabled by the object docsIfExt2CmtsMscGlobalEnable. channelEnabled(1) S-CDMA Maximum Scheduled Codes is enabled in the UCD TLV-17. channelDisabled(2) S-CDMA Maximum Scheduled Codes is disabled in the UCD TLV-17 or a UCD has been sent that does not contain that TLV. Dormant(3) The CMTS channel is being set to channelEnabled(2) but MSC is globally disabled (docsIfExt2CmtsMscGlobalEnable is false(2) ). This value is explicitly read-only.")
_DocsIfExt2CmtsUpChannelMSCTotalCMs_Type = Gauge32
_DocsIfExt2CmtsUpChannelMSCTotalCMs_Object = MibTableColumn
docsIfExt2CmtsUpChannelMSCTotalCMs = _DocsIfExt2CmtsUpChannelMSCTotalCMs_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 3, 1, 2),
    _DocsIfExt2CmtsUpChannelMSCTotalCMs_Type()
)
docsIfExt2CmtsUpChannelMSCTotalCMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMSCTotalCMs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMSCTotalCMs.setDescription("Total number of CMs with docsIfCmtsCmStatusValue of registrationComplete with MSC active.")


class _DocsIfExt2CmtsUpChannelMSCLimitIUC1_Type(Unsigned32):
    """Custom type docsIfExt2CmtsUpChannelMSCLimitIUC1 based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 128),
    )


_DocsIfExt2CmtsUpChannelMSCLimitIUC1_Type.__name__ = "Unsigned32"
_DocsIfExt2CmtsUpChannelMSCLimitIUC1_Object = MibTableColumn
docsIfExt2CmtsUpChannelMSCLimitIUC1 = _DocsIfExt2CmtsUpChannelMSCLimitIUC1_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 3, 1, 3),
    _DocsIfExt2CmtsUpChannelMSCLimitIUC1_Type()
)
docsIfExt2CmtsUpChannelMSCLimitIUC1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMSCLimitIUC1.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMSCLimitIUC1.setUnits("codes")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMSCLimitIUC1.setDescription("Indicates that, in order to prevent CMs from exceeding MSC, the CMTS will limit the scheduling of broadcast IUC1 to at most this many SCDMA codes per SCMDA frame.")


class _DocsIfExt2CmtsUpChannelMSCMinimumValue_Type(Unsigned32):
    """Custom type docsIfExt2CmtsUpChannelMSCMinimumValue based on Unsigned32"""
    defaultValue = 4

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4, 128),
    )


_DocsIfExt2CmtsUpChannelMSCMinimumValue_Type.__name__ = "Unsigned32"
_DocsIfExt2CmtsUpChannelMSCMinimumValue_Object = MibTableColumn
docsIfExt2CmtsUpChannelMSCMinimumValue = _DocsIfExt2CmtsUpChannelMSCMinimumValue_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 3, 1, 4),
    _DocsIfExt2CmtsUpChannelMSCMinimumValue_Type()
)
docsIfExt2CmtsUpChannelMSCMinimumValue.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMSCMinimumValue.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMSCMinimumValue.setUnits("codes")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelMSCMinimumValue.setDescription("When Maximum Scheduled Codes is enabled, instructs the CMTS to assign cable modems MSC values no less than this value.")
_DocsIfExt2CmtsUpChannelTable_Object = MibTable
docsIfExt2CmtsUpChannelTable = _DocsIfExt2CmtsUpChannelTable_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 4)
)
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelTable.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelTable.setDescription("This table extends the docsIfUpstreamChannelTable to report additional upstream status information.")
_DocsIfExt2CmtsUpChannelEntry_Object = MibTableRow
docsIfExt2CmtsUpChannelEntry = _DocsIfExt2CmtsUpChannelEntry_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 4, 1)
)
docsIfExt2CmtsUpChannelEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelEntry.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelEntry.setDescription("An entry for upstream status information.")
_DocsIfExt2CmtsUpChannelTotalCMs_Type = Gauge32
_DocsIfExt2CmtsUpChannelTotalCMs_Object = MibTableColumn
docsIfExt2CmtsUpChannelTotalCMs = _DocsIfExt2CmtsUpChannelTotalCMs_Object(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 1, 3, 4, 1, 1),
    _DocsIfExt2CmtsUpChannelTotalCMs_Type()
)
docsIfExt2CmtsUpChannelTotalCMs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelTotalCMs.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsUpChannelTotalCMs.setDescription("Total number of CMs with docsIfCmtsCmStatusValue of registrationComplete.")
_DocsIfExt2Conformance_ObjectIdentity = ObjectIdentity
docsIfExt2Conformance = _DocsIfExt2Conformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 2)
)
_DocsIfExt2Compliances_ObjectIdentity = ObjectIdentity
docsIfExt2Compliances = _DocsIfExt2Compliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 2, 1)
)
_DocsIfExt2Groups_ObjectIdentity = ObjectIdentity
docsIfExt2Groups = _DocsIfExt2Groups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 2, 2)
)

# Managed Objects groups

docsIfExt2CmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 2, 2, 1)
)
docsIfExt2CmGroup.setObjects(
      *(("DOCS-IFEXT2-MIB", "docsIfExt2CmMscStatusState"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmMscStatusPowerShortfall"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmMscStatusCodeRatio"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmMscStatusMaximumScheduledCodes"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmMscStatusPowerHeadroom"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmMscStatusEffectivePower"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmMscStatusIUC2Control"))
)
if mibBuilder.loadTexts:
    docsIfExt2CmGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmGroup.setDescription("Group of objects implemented in Cable Modems.")

docsIfExt2CmtsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 2, 2, 2)
)
docsIfExt2CmtsGroup.setObjects(
      *(("DOCS-IFEXT2-MIB", "docsIfExt2CmtsMscGlobalEnable"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsCmMscStatusPowerShortfall"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsCmMscStatusCodeRatio"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsCmMscStatusMaximumScheduledCodes"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsCmMscStatusPowerHeadroom"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsCmMscStatusMeasuredSNR"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsCmMscStatusEffectiveSNR"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsUpChannelMscState"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsUpChannelMSCTotalCMs"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsUpChannelMSCLimitIUC1"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsUpChannelMSCMinimumValue"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsUpChannelTotalCMs"))
)
if mibBuilder.loadTexts:
    docsIfExt2CmtsGroup.setStatus("current")
if mibBuilder.loadTexts:
    docsIfExt2CmtsGroup.setDescription("Group of objects implemented in Cable Modem Termination Systems.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

docsIfExt2Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5, 2, 1, 1)
)
docsIfExt2Compliance.setObjects(
      *(("DOCS-IFEXT2-MIB", "docsIfExt2CmGroup"),
        ("DOCS-IFEXT2-MIB", "docsIfExt2CmtsGroup"))
)
if mibBuilder.loadTexts:
    docsIfExt2Compliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    docsIfExt2Compliance.setDescription("The compliance statement for DOCSIS 20 enhanced features.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOCS-IFEXT2-MIB",
    **{"docsIfExt2Mib": docsIfExt2Mib,
       "docsIfExt2Notifications": docsIfExt2Notifications,
       "docsIfExt2MibObjects": docsIfExt2MibObjects,
       "docsIfExt2BaseObjects": docsIfExt2BaseObjects,
       "docsIfExt2CmObjects": docsIfExt2CmObjects,
       "docsIfExt2CmMscStatusTable": docsIfExt2CmMscStatusTable,
       "docsIfExt2CmMscStatusEntry": docsIfExt2CmMscStatusEntry,
       "docsIfExt2CmMscStatusState": docsIfExt2CmMscStatusState,
       "docsIfExt2CmMscStatusPowerShortfall": docsIfExt2CmMscStatusPowerShortfall,
       "docsIfExt2CmMscStatusCodeRatio": docsIfExt2CmMscStatusCodeRatio,
       "docsIfExt2CmMscStatusMaximumScheduledCodes": docsIfExt2CmMscStatusMaximumScheduledCodes,
       "docsIfExt2CmMscStatusPowerHeadroom": docsIfExt2CmMscStatusPowerHeadroom,
       "docsIfExt2CmMscStatusEffectivePower": docsIfExt2CmMscStatusEffectivePower,
       "docsIfExt2CmMscStatusIUC2Control": docsIfExt2CmMscStatusIUC2Control,
       "docsIfExt2CmtsObjects": docsIfExt2CmtsObjects,
       "docsIfExt2CmtsMscGlobalEnable": docsIfExt2CmtsMscGlobalEnable,
       "docsIfExt2CmtsCmMscStatusTable": docsIfExt2CmtsCmMscStatusTable,
       "docsIfExt2CmtsCmMscStatusEntry": docsIfExt2CmtsCmMscStatusEntry,
       "docsIfExt2CmtsCmMscStatusPowerShortfall": docsIfExt2CmtsCmMscStatusPowerShortfall,
       "docsIfExt2CmtsCmMscStatusCodeRatio": docsIfExt2CmtsCmMscStatusCodeRatio,
       "docsIfExt2CmtsCmMscStatusMaximumScheduledCodes": docsIfExt2CmtsCmMscStatusMaximumScheduledCodes,
       "docsIfExt2CmtsCmMscStatusPowerHeadroom": docsIfExt2CmtsCmMscStatusPowerHeadroom,
       "docsIfExt2CmtsCmMscStatusMeasuredSNR": docsIfExt2CmtsCmMscStatusMeasuredSNR,
       "docsIfExt2CmtsCmMscStatusEffectiveSNR": docsIfExt2CmtsCmMscStatusEffectiveSNR,
       "docsIfExt2CmtsUpChannelMscTable": docsIfExt2CmtsUpChannelMscTable,
       "docsIfExt2CmtsUpChannelMscEntry": docsIfExt2CmtsUpChannelMscEntry,
       "docsIfExt2CmtsUpChannelMscState": docsIfExt2CmtsUpChannelMscState,
       "docsIfExt2CmtsUpChannelMSCTotalCMs": docsIfExt2CmtsUpChannelMSCTotalCMs,
       "docsIfExt2CmtsUpChannelMSCLimitIUC1": docsIfExt2CmtsUpChannelMSCLimitIUC1,
       "docsIfExt2CmtsUpChannelMSCMinimumValue": docsIfExt2CmtsUpChannelMSCMinimumValue,
       "docsIfExt2CmtsUpChannelTable": docsIfExt2CmtsUpChannelTable,
       "docsIfExt2CmtsUpChannelEntry": docsIfExt2CmtsUpChannelEntry,
       "docsIfExt2CmtsUpChannelTotalCMs": docsIfExt2CmtsUpChannelTotalCMs,
       "docsIfExt2Conformance": docsIfExt2Conformance,
       "docsIfExt2Compliances": docsIfExt2Compliances,
       "docsIfExt2Compliance": docsIfExt2Compliance,
       "docsIfExt2Groups": docsIfExt2Groups,
       "docsIfExt2CmGroup": docsIfExt2CmGroup,
       "docsIfExt2CmtsGroup": docsIfExt2CmtsGroup}
)
