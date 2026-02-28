# SNMP MIB module (CISCO-WIRELESS-P2MP-RF-METRICS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WIRELESS-P2MP-RF-METRICS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:22:21 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CwrCollectionAction,
 CwrCollectionStatus,
 CwrFixedPointPrecision,
 CwrFixedPointScale,
 CwrFixedPointValue,
 CwrThreshLimitType,
 CwrUpdateTime,
 P2mpRadioSignalAttribute,
 P2mpSnapshotAttribute) = mibBuilder.importSymbols(
    "CISCO-WIRELESS-TC-MIB",
    "CwrCollectionAction",
    "CwrCollectionStatus",
    "CwrFixedPointPrecision",
    "CwrFixedPointScale",
    "CwrFixedPointValue",
    "CwrThreshLimitType",
    "CwrUpdateTime",
    "P2mpRadioSignalAttribute",
    "P2mpSnapshotAttribute")

(OwnerString,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "OwnerString",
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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoWirelessRfMetricsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180)
)
if mibBuilder.loadTexts:
    ciscoWirelessRfMetricsMIB.setLastUpdated("200004191910Z")
if mibBuilder.loadTexts:
    ciscoWirelessRfMetricsMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoWirelessRfMetricsMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: wireless-nms@cisco.com")
if mibBuilder.loadTexts:
    ciscoWirelessRfMetricsMIB.setDescription("This is the MIB Module for the Cisco Wireless Radio Point to MultiPoint interface specification.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_P2mpRadioHistoryGroup_ObjectIdentity = ObjectIdentity
p2mpRadioHistoryGroup = _P2mpRadioHistoryGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1)
)
_P2mpHistCtrlTable_Object = MibTable
p2mpHistCtrlTable = _P2mpHistCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1)
)
if mibBuilder.loadTexts:
    p2mpHistCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistCtrlTable.setDescription("This table contains information about histograms configured in hardware.")
_P2mpHistCtrlEntry_Object = MibTableRow
p2mpHistCtrlEntry = _P2mpHistCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1)
)
p2mpHistCtrlEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistSuMacAddress"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistClass"),
)
if mibBuilder.loadTexts:
    p2mpHistCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistCtrlEntry.setDescription("This represents one entry in the p2mpHistCtrlTable. This table is indexed by ifIndex, p2mpHistSuMacAddress, and p2mpHistClass. At the head end: Histograms can be created on each upstream channel either on a per channel or per subscriber unit basis. When histograms are created on a per subscriber unit basis, the user must specify the subscriber unit's MAC address and the ifIndex of the MAC layer (propDocsWirelessMaclayer) at the head end. When histograms are created on a per channel basis, the user must set the MAC address to zero(00 00 00 00 00 00). The channel ID is specified by the ifIndex of the upstream channel. Hence, when creating histograms on a per channel basis, the ifIndex must be set to the ifIndex of the upstream channel (propDocsWirelessUpstream) on which the histogram is to be created. At the subscriber end: Histograms can only be created on the downstream channel. Since there is only one downstream channel, histograms cannot be created per channel ID. Hence, when a histogram is created, the user must set the MAC address (p2mpHistSuMacAdress) to zero(00 00 00 00 00 00). The ifIndex must be set to the ifIndex of the downstream channel (propDocsWirelessDownstream).")
_P2mpHistSuMacAddress_Type = MacAddress
_P2mpHistSuMacAddress_Object = MibTableColumn
p2mpHistSuMacAddress = _P2mpHistSuMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 1),
    _P2mpHistSuMacAddress_Type()
)
p2mpHistSuMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpHistSuMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistSuMacAddress.setDescription("This object is used to index this table. At the head end: When a histogram is created on a per subscriber unit basis, this object should reflect the MAC address of the subscriber unit. When a histogram is created on a per channel basis, this object must be set to zero(00 00 00 00 00 00). At the subscriber end: When creating a histogram, this object must always be set to zero (00 00 00 00 00 00).")
_P2mpHistClass_Type = P2mpRadioSignalAttribute
_P2mpHistClass_Object = MibTableColumn
p2mpHistClass = _P2mpHistClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 2),
    _P2mpHistClass_Type()
)
p2mpHistClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpHistClass.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistClass.setDescription("This objects used to index this table. It represents the attribute that is being histogrammed.")


class _P2mpHistSize_Type(Integer32):
    """Custom type p2mpHistSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("fine", 1),
          ("coarse", 2))
    )


_P2mpHistSize_Type.__name__ = "Integer32"
_P2mpHistSize_Object = MibTableColumn
p2mpHistSize = _P2mpHistSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 3),
    _P2mpHistSize_Type()
)
p2mpHistSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpHistSize.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistSize.setDescription("This object lets the user select the granularity of the histogram. The number of bins used for the capture in each category is hardware dependent.")
_P2mpHistSumScale_Type = CwrFixedPointScale
_P2mpHistSumScale_Object = MibTableColumn
p2mpHistSumScale = _P2mpHistSumScale_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 4),
    _P2mpHistSumScale_Type()
)
p2mpHistSumScale.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpHistSumScale.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistSumScale.setDescription("This variable indicates the exponent to apply to the fixed-point values in the histogram summary table.")
_P2mpHistSumPrecision_Type = CwrFixedPointPrecision
_P2mpHistSumPrecision_Object = MibTableColumn
p2mpHistSumPrecision = _P2mpHistSumPrecision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 5),
    _P2mpHistSumPrecision_Type()
)
p2mpHistSumPrecision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpHistSumPrecision.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistSumPrecision.setDescription("This variable indicates the number of decimal places used for precision when interpreting the fixed-point values in the histogram summary table.")


class _P2mpStartBinValue_Type(Integer32):
    """Custom type p2mpStartBinValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483647, 2147483647),
    )


_P2mpStartBinValue_Type.__name__ = "Integer32"
_P2mpStartBinValue_Object = MibTableColumn
p2mpStartBinValue = _P2mpStartBinValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 6),
    _P2mpStartBinValue_Type()
)
p2mpStartBinValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpStartBinValue.setStatus("current")
if mibBuilder.loadTexts:
    p2mpStartBinValue.setDescription("This object represents the maximum of the values that will be collected in the first bin of the histogram. All values <= p2mpStartBinValue are kept in the first histogram bin.")


class _P2mpEndBinValue_Type(Integer32):
    """Custom type p2mpEndBinValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483647, 2147483647),
    )


_P2mpEndBinValue_Type.__name__ = "Integer32"
_P2mpEndBinValue_Object = MibTableColumn
p2mpEndBinValue = _P2mpEndBinValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 7),
    _P2mpEndBinValue_Type()
)
p2mpEndBinValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpEndBinValue.setStatus("current")
if mibBuilder.loadTexts:
    p2mpEndBinValue.setDescription("This object represents the minimum of the values that will be collected in the last bin of the histogram. All values >= p2mpEndBinValue are kept in the last histogram bin.")
_P2mpCollDuration_Type = CwrUpdateTime
_P2mpCollDuration_Object = MibTableColumn
p2mpCollDuration = _P2mpCollDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 8),
    _P2mpCollDuration_Type()
)
p2mpCollDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpCollDuration.setStatus("current")
if mibBuilder.loadTexts:
    p2mpCollDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    p2mpCollDuration.setDescription("This object specifies the duration for which this histogram must be accumulated. After successfully accumulating data for this amount of time the collection stops and the p2mpHistStatus changes to statusCaptured.")
_P2mpUpdateRate_Type = CwrUpdateTime
_P2mpUpdateRate_Object = MibTableColumn
p2mpUpdateRate = _P2mpUpdateRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 9),
    _P2mpUpdateRate_Type()
)
p2mpUpdateRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpUpdateRate.setStatus("current")
if mibBuilder.loadTexts:
    p2mpUpdateRate.setUnits("seconds")
if mibBuilder.loadTexts:
    p2mpUpdateRate.setDescription("This object represents rate at which snapshots of the histogram will be available.")
_P2mpPeriodicSum_Type = TruthValue
_P2mpPeriodicSum_Object = MibTableColumn
p2mpPeriodicSum = _P2mpPeriodicSum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 10),
    _P2mpPeriodicSum_Type()
)
p2mpPeriodicSum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpPeriodicSum.setStatus("current")
if mibBuilder.loadTexts:
    p2mpPeriodicSum.setDescription("The histogram data is updated every p2mpUpdateRate seconds. When set to true(1), the latest histogram data set is summed with the previous histogram data set and the p2mpHistSummaryTable will reflect cumulative values. When set to false(2), only the latest data set is made available and the p2mpHistSummarytable will reflect the latest values.")
_P2mpHistOwner_Type = OwnerString
_P2mpHistOwner_Object = MibTableColumn
p2mpHistOwner = _P2mpHistOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 11),
    _P2mpHistOwner_Type()
)
p2mpHistOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpHistOwner.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistOwner.setDescription("This object identifies management station that created this histogram specification.")
_P2mpHistAction_Type = CwrCollectionAction
_P2mpHistAction_Object = MibTableColumn
p2mpHistAction = _P2mpHistAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 12),
    _P2mpHistAction_Type()
)
p2mpHistAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpHistAction.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistAction.setDescription("This object represents the action to be carried out on this histogram specification. If a histogram has been successfully captured then it must be cleared before an other capture may be initiated.")
_P2mpHistStatus_Type = CwrCollectionStatus
_P2mpHistStatus_Object = MibTableColumn
p2mpHistStatus = _P2mpHistStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 13),
    _P2mpHistStatus_Type()
)
p2mpHistStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpHistStatus.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistStatus.setDescription("This object represents the current state of this histogram. Once the histogram collection is complete the status changes to statusCaptured and the data is available for use. None of the parameters of a histogram specification may be modified when the specification is in statusInProgress. A statusCaptured or statusStopped histogram must be actionClear'ed before it can be restarted. The histogram may be read accurately between the p2mpUpdateRate intervals. If the read spans across the update time data from the previous and current updates can be mingled.")
_P2mpHistRowStatus_Type = RowStatus
_P2mpHistRowStatus_Object = MibTableColumn
p2mpHistRowStatus = _P2mpHistRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 1, 1, 14),
    _P2mpHistRowStatus_Type()
)
p2mpHistRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpHistRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistRowStatus.setDescription("This object may be used to create or delete a histogram control specification.")
_P2mpHistSummaryTable_Object = MibTable
p2mpHistSummaryTable = _P2mpHistSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 2)
)
if mibBuilder.loadTexts:
    p2mpHistSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistSummaryTable.setDescription("This table contains histogram Summary collected based on the specifications in the p2mpHistCtrlTable.")
_P2mpHistSummaryEntry_Object = MibTableRow
p2mpHistSummaryEntry = _P2mpHistSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 2, 1)
)
p2mpHistSummaryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistSuMacAddress"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistClass"),
)
if mibBuilder.loadTexts:
    p2mpHistSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistSummaryEntry.setDescription("This represents one entry in the p2mpHistSummaryTable. At the head end: When viewing the summary of a histogram that was created for a specific subscriber unit, the user must specify the subscriber unit's MAC address and the ifIndex of the MAC layer at the head end. When viewing the summary of a histogram created for a specific channel, the user must set the MAC address to zero (00 00 00 00 00 00). The ifIndex is the upstream channel on which the histogram was created. At the subscriber end: The user sets the MAC address (p2mpHistSuMacAdress) to zero(00 00 00 00 00 00). The ifIndex is the channel ID of the downstream channel.")
_P2mpHistUpdateTime_Type = CwrUpdateTime
_P2mpHistUpdateTime_Object = MibTableColumn
p2mpHistUpdateTime = _P2mpHistUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 2, 1, 1),
    _P2mpHistUpdateTime_Type()
)
p2mpHistUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpHistUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistUpdateTime.setUnits("seconds")
if mibBuilder.loadTexts:
    p2mpHistUpdateTime.setDescription("This object represents the sysUpTime when this histogram was retrieved from hardware.")
_P2mpHistMin_Type = CwrFixedPointValue
_P2mpHistMin_Object = MibTableColumn
p2mpHistMin = _P2mpHistMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 2, 1, 2),
    _P2mpHistMin_Type()
)
p2mpHistMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpHistMin.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistMin.setDescription("This object represents minimum value seen in this histogram.")
_P2mpHistMax_Type = CwrFixedPointValue
_P2mpHistMax_Object = MibTableColumn
p2mpHistMax = _P2mpHistMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 2, 1, 3),
    _P2mpHistMax_Type()
)
p2mpHistMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpHistMax.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistMax.setDescription("This object represents maximum value seen in this histogram.")
_P2mpHistMean_Type = CwrFixedPointValue
_P2mpHistMean_Object = MibTableColumn
p2mpHistMean = _P2mpHistMean_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 2, 1, 4),
    _P2mpHistMean_Type()
)
p2mpHistMean.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpHistMean.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistMean.setDescription("This object represents mean of the values in this histogram.")
_P2mpHistDataTable_Object = MibTable
p2mpHistDataTable = _P2mpHistDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 3)
)
if mibBuilder.loadTexts:
    p2mpHistDataTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistDataTable.setDescription("This table contains histogram values collected based on the specifications in the p2mpHistCtrlTable.")
_P2mpHistDataEntry_Object = MibTableRow
p2mpHistDataEntry = _P2mpHistDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 3, 1)
)
p2mpHistDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistSuMacAddress"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistClass"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistBinIndex"),
)
if mibBuilder.loadTexts:
    p2mpHistDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistDataEntry.setDescription("This represents one entry in the p2mpHistDataTable. At the head end: When viewing the data of a histogram that was created for a specific subscriber unit, the user must specify the subscriber unit's MAC address and the ifIndex of the MAC layer at the head end. When viewing the data of a histogram created for a specific channel, the user must set the MAC address to zero (00 00 00 00 00 00). The ifIndex is the upstream channel on which the histogram was created. At the subscriber end: The user sets the MAC address (p2mpHistSuMacAdress) to zero(00 00 00 00 00 00). The ifIndex is the channel ID of the downstream channel.")


class _P2mpHistBinIndex_Type(Integer32):
    """Custom type p2mpHistBinIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_P2mpHistBinIndex_Type.__name__ = "Integer32"
_P2mpHistBinIndex_Object = MibTableColumn
p2mpHistBinIndex = _P2mpHistBinIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 3, 1, 1),
    _P2mpHistBinIndex_Type()
)
p2mpHistBinIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpHistBinIndex.setStatus("current")
if mibBuilder.loadTexts:
    p2mpHistBinIndex.setDescription("This object represents the histogram bin number for the value in p2mpValue.")


class _P2mpValue_Type(Integer32):
    """Custom type p2mpValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_P2mpValue_Type.__name__ = "Integer32"
_P2mpValue_Object = MibTableColumn
p2mpValue = _P2mpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 1, 3, 1, 2),
    _P2mpValue_Type()
)
p2mpValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpValue.setStatus("current")
if mibBuilder.loadTexts:
    p2mpValue.setDescription("This object represents the value in the histogram bin p2mpHistBinIndex.")
_P2mpRadioTimelineGroup_ObjectIdentity = ObjectIdentity
p2mpRadioTimelineGroup = _P2mpRadioTimelineGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2)
)
_P2mpTlCtrlTable_Object = MibTable
p2mpTlCtrlTable = _P2mpTlCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1)
)
if mibBuilder.loadTexts:
    p2mpTlCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlCtrlTable.setDescription("This table contains information about timelines configured in hardware. When radio signal data is collected it will be stored in a buffer of size p2mpTlNumDataValues which may be later retrieved.")
_P2mpTlCtrlEntry_Object = MibTableRow
p2mpTlCtrlEntry = _P2mpTlCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1)
)
p2mpTlCtrlEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlSuMacAddress"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlClass"),
)
if mibBuilder.loadTexts:
    p2mpTlCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlCtrlEntry.setDescription("This represents one entry in the p2mpTlCtrlTable. This table is indexed by ifIndex, p2mpTlSuMacAddress, and p2mpTlClass. At the head end: Timelines can be created on each upstream channel either on a per channel or per subscriber unit basis. When timelines are created on a per subscriber unit basis, the user must specify the subscriber unit's MAC address and the ifIndex of the MAC layer (propDocsWirelessMaclayer) at the head end. When timelines are created on a per channel basis, the user must set the MAC address to zero(00 00 00 00 00 00). The channel ID is specified by the ifIndex of the upstream channel. Hence, when creating timelines on a per channel basis, the ifIndex must be set to the ifIndex of the upstream channel on which the timeline is to be created At the subscriber end: Timelines can only be created on the downstream channel. Since there is only one downstream channel, timelines cannot be created per channel ID. Hence, when a timeline is created, the user must set the MAC address (p2mpTlSuMacAdress) to zero(00 00 00 00 00 00). The ifIndex must be set to the ifIndex of the downstream channel (propDocsWirelessDownstream).")
_P2mpTlSuMacAddress_Type = MacAddress
_P2mpTlSuMacAddress_Object = MibTableColumn
p2mpTlSuMacAddress = _P2mpTlSuMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 1),
    _P2mpTlSuMacAddress_Type()
)
p2mpTlSuMacAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpTlSuMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlSuMacAddress.setDescription("This object is used to index this table. At the head end: When a timeline is created on a per subscriber unit basis, this object should reflect the MAC address of the subscriber unit. When a timeline is created on a per channel basis, this object must be set to zero(00 00 00 00 00 00). At the subscriber end: When creating a timeline, this object must always be set to zero (00 00 00 00 00 00).")
_P2mpTlClass_Type = P2mpRadioSignalAttribute
_P2mpTlClass_Object = MibTableColumn
p2mpTlClass = _P2mpTlClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 2),
    _P2mpTlClass_Type()
)
p2mpTlClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpTlClass.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlClass.setDescription("This object represents the attribute for which a timline capture is requested. When a timeline is requested p2mpBufSize worth of data will be captured.")
_P2mpTlThreshAttribute_Type = P2mpRadioSignalAttribute
_P2mpTlThreshAttribute_Object = MibTableColumn
p2mpTlThreshAttribute = _P2mpTlThreshAttribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 3),
    _P2mpTlThreshAttribute_Type()
)
p2mpTlThreshAttribute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpTlThreshAttribute.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlThreshAttribute.setDescription("This object, along with p2mpTlThreshType, identifies the threshold in the p2mpThresholdTable responsible for trigerring this timeline. When this object's value is none(0), it implies that there is no threshold associated with this timeline.")
_P2mpTlThreshType_Type = CwrThreshLimitType
_P2mpTlThreshType_Object = MibTableColumn
p2mpTlThreshType = _P2mpTlThreshType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 4),
    _P2mpTlThreshType_Type()
)
p2mpTlThreshType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpTlThreshType.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlThreshType.setDescription("This object, along with p2mpTlThreshAttribute, identifies the threshold in the p2mpThresholdTable responsible for trigerring this timeline. When this object's value is none(0), it implies that there is no threshold associated with this timeline.")


class _P2mpTlNumDataValues_Type(Integer32):
    """Custom type p2mpTlNumDataValues based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_P2mpTlNumDataValues_Type.__name__ = "Integer32"
_P2mpTlNumDataValues_Object = MibTableColumn
p2mpTlNumDataValues = _P2mpTlNumDataValues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 5),
    _P2mpTlNumDataValues_Type()
)
p2mpTlNumDataValues.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpTlNumDataValues.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlNumDataValues.setUnits("number of data values")
if mibBuilder.loadTexts:
    p2mpTlNumDataValues.setDescription("This object indicates the number of data values to be captured for this timeline. The captured data can be viewed by reading the p2mpTlDataTable.")
_P2mpTlDataScale_Type = CwrFixedPointScale
_P2mpTlDataScale_Object = MibTableColumn
p2mpTlDataScale = _P2mpTlDataScale_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 6),
    _P2mpTlDataScale_Type()
)
p2mpTlDataScale.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpTlDataScale.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlDataScale.setDescription("This variable indicates the exponent to apply to the fixed-point values in the timeline data table.")
_P2mpTlDataPrecision_Type = CwrFixedPointPrecision
_P2mpTlDataPrecision_Object = MibTableColumn
p2mpTlDataPrecision = _P2mpTlDataPrecision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 7),
    _P2mpTlDataPrecision_Type()
)
p2mpTlDataPrecision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpTlDataPrecision.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlDataPrecision.setDescription("This variable indicates the number of decimal places used for precision when interpreting the fixed-point values in the timeline data table.")


class _P2mpTlSamplePeriod_Type(Integer32):
    """Custom type p2mpTlSamplePeriod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_P2mpTlSamplePeriod_Type.__name__ = "Integer32"
_P2mpTlSamplePeriod_Object = MibTableColumn
p2mpTlSamplePeriod = _P2mpTlSamplePeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 8),
    _P2mpTlSamplePeriod_Type()
)
p2mpTlSamplePeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpTlSamplePeriod.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlSamplePeriod.setUnits("milliseconds")
if mibBuilder.loadTexts:
    p2mpTlSamplePeriod.setDescription("This lets the user specify the time in milliseconds between consecutive timeline samples. The special value of '0' indicates that the timeline will be sampled on every burst of data. The number of bursts in one milliseconds depends on the modulation profile.")
_P2mpTlAction_Type = CwrCollectionAction
_P2mpTlAction_Object = MibTableColumn
p2mpTlAction = _P2mpTlAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 9),
    _P2mpTlAction_Type()
)
p2mpTlAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpTlAction.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlAction.setDescription("This object represents the action to be carried out on this timeline specification. If a timeline has been successfully captured then it must be cleared before another capture may be initiated.")


class _P2mpTlPostTrigBufMgmt_Type(Integer32):
    """Custom type p2mpTlPostTrigBufMgmt based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("preTrigger", 1),
          ("postTrigger", 2))
    )


_P2mpTlPostTrigBufMgmt_Type.__name__ = "Integer32"
_P2mpTlPostTrigBufMgmt_Object = MibTableColumn
p2mpTlPostTrigBufMgmt = _P2mpTlPostTrigBufMgmt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 10),
    _P2mpTlPostTrigBufMgmt_Type()
)
p2mpTlPostTrigBufMgmt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpTlPostTrigBufMgmt.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlPostTrigBufMgmt.setDescription("Once a trigger fires, this object determines which portion of the collected data to capture for use. If it is: preTrigger(1) : Then most of the data collected prior to trigger is captured. postTrigger(2): Then most of the data collected after the trigger is captured.")
_P2mpTlOwner_Type = OwnerString
_P2mpTlOwner_Object = MibTableColumn
p2mpTlOwner = _P2mpTlOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 11),
    _P2mpTlOwner_Type()
)
p2mpTlOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpTlOwner.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlOwner.setDescription("This object identifies the management station that created this timeline specification.")
_P2mpTlStatus_Type = CwrCollectionStatus
_P2mpTlStatus_Object = MibTableColumn
p2mpTlStatus = _P2mpTlStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 12),
    _P2mpTlStatus_Type()
)
p2mpTlStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpTlStatus.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlStatus.setDescription("This object represents the current state of this timeline. Once the timeline collection is complete the status changes to statusCaptured and the data is available for use. None of the parameters of a timeline specification may be modified when the specification is in statusInProgress. A statusCaptured or statusStopped timeline must be actionClear'ed before it can be restarted.")
_P2mpTlRowStatus_Type = RowStatus
_P2mpTlRowStatus_Object = MibTableColumn
p2mpTlRowStatus = _P2mpTlRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 1, 1, 13),
    _P2mpTlRowStatus_Type()
)
p2mpTlRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpTlRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlRowStatus.setDescription("This object may be used to create or delete a timeline control specification. Once created data sampling starts based on the value of p2mpTlAction.")
_P2mpTlSummaryTable_Object = MibTable
p2mpTlSummaryTable = _P2mpTlSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 2)
)
if mibBuilder.loadTexts:
    p2mpTlSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlSummaryTable.setDescription("This table contains Timeline Summary collected based on the specifications in the p2mpTlCtrlTable.")
_P2mpTlSummaryEntry_Object = MibTableRow
p2mpTlSummaryEntry = _P2mpTlSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 2, 1)
)
p2mpTlSummaryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlSuMacAddress"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlClass"),
)
if mibBuilder.loadTexts:
    p2mpTlSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlSummaryEntry.setDescription("This represents one entry in the p2mpTlSummaryTable. At the head end: When viewing the summary of a timeline created for a specific subscriber unit, the user must specify the subscriber unit's MAC address and the ifIndex of the MAC layer at the head end. When viewing the summary of a timeline created for a specific channel, the user must set the MAC address to zero(00 00 00 00 00 00). The ifIndex is the upstream channel on which the timeline was created. At the subscriber end: The user sets the MAC address (p2mpTlSuMacAdress) to zero(00 00 00 00 00 00). The ifIndex is the channel ID of the downstream channel.")
_P2mpTlUpdateTime_Type = CwrUpdateTime
_P2mpTlUpdateTime_Object = MibTableColumn
p2mpTlUpdateTime = _P2mpTlUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 2, 1, 1),
    _P2mpTlUpdateTime_Type()
)
p2mpTlUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpTlUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlUpdateTime.setUnits("seconds")
if mibBuilder.loadTexts:
    p2mpTlUpdateTime.setDescription("This object represents the sysUpTime when this timeline capture was completed.")


class _P2mpTlNumValues_Type(Integer32):
    """Custom type p2mpTlNumValues based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_P2mpTlNumValues_Type.__name__ = "Integer32"
_P2mpTlNumValues_Object = MibTableColumn
p2mpTlNumValues = _P2mpTlNumValues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 2, 1, 2),
    _P2mpTlNumValues_Type()
)
p2mpTlNumValues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpTlNumValues.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlNumValues.setDescription("This object represents the number of values available in the timeline")


class _P2mpTlTriggerLoc_Type(Integer32):
    """Custom type p2mpTlTriggerLoc based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_P2mpTlTriggerLoc_Type.__name__ = "Integer32"
_P2mpTlTriggerLoc_Object = MibTableColumn
p2mpTlTriggerLoc = _P2mpTlTriggerLoc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 2, 1, 3),
    _P2mpTlTriggerLoc_Type()
)
p2mpTlTriggerLoc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpTlTriggerLoc.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlTriggerLoc.setDescription("This object contains the value of p2mpTlValueIndex which represents the entry in the p2mpTlDataTable that caused the stop trigger to fire, thereby resulting in this timeline to be collected.")
_P2mpTlDataTable_Object = MibTable
p2mpTlDataTable = _P2mpTlDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 3)
)
if mibBuilder.loadTexts:
    p2mpTlDataTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlDataTable.setDescription("This table contains timeline values collected based on the specifications in the p2mpTlCtrlTable.")
_P2mpTlDataEntry_Object = MibTableRow
p2mpTlDataEntry = _P2mpTlDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 3, 1)
)
p2mpTlDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlSuMacAddress"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlClass"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlValueIndex"),
)
if mibBuilder.loadTexts:
    p2mpTlDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlDataEntry.setDescription("This represents one entry in the p2mpTlDataTable. At the head end: When viewing the data of a timeline created for a specific subscriber unit, the user must specify the subscriber unit's MAC address and the ifIndex of the MAC layer at the head end. When viewing the data of a timeline created for a specific channel, the user must set the MAC address to zero(00 00 00 00 00 00). The ifIndex is the upstream channel on which the timeline was created. At the subscriber end: The user sets the MAC address (p2mpTlSuMacAdress) to zero(00 00 00 00 00 00). The ifIndex is the channel ID of the downstream channel.")


class _P2mpTlValueIndex_Type(Integer32):
    """Custom type p2mpTlValueIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_P2mpTlValueIndex_Type.__name__ = "Integer32"
_P2mpTlValueIndex_Object = MibTableColumn
p2mpTlValueIndex = _P2mpTlValueIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 3, 1, 1),
    _P2mpTlValueIndex_Type()
)
p2mpTlValueIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpTlValueIndex.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlValueIndex.setDescription("This object is the index into the timeline data.")
_P2mpTlValue_Type = CwrFixedPointValue
_P2mpTlValue_Object = MibTableColumn
p2mpTlValue = _P2mpTlValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 2, 3, 1, 2),
    _P2mpTlValue_Type()
)
p2mpTlValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpTlValue.setStatus("current")
if mibBuilder.loadTexts:
    p2mpTlValue.setDescription("This object represents the radio signal data sampled.")
_P2mpRadioThresholdGroup_ObjectIdentity = ObjectIdentity
p2mpRadioThresholdGroup = _P2mpRadioThresholdGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3)
)
_P2mpThresholdTable_Object = MibTable
p2mpThresholdTable = _P2mpThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 1)
)
if mibBuilder.loadTexts:
    p2mpThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpThresholdTable.setDescription("This table enables the user to establish thresholds for the radio signals analyzed on the radio interface.")
_P2mpThresholdEntry_Object = MibTableRow
p2mpThresholdEntry = _P2mpThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 1, 1)
)
p2mpThresholdEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshSuMacAddr"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshAttribute"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshType"),
)
if mibBuilder.loadTexts:
    p2mpThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpThresholdEntry.setDescription("This represents one entry in the p2mpThresholdTable. At the head end: Thresholds can be created on each upstream channel either on a per channel or per subscriber unit basis. When creating thresholds on a per subscriber unit basis, the user must specify the subscriber unit's MAC address and the ifIndex of the MAC layer (propDocsWirelessMaclayer) at the head end. When creating thresholds on a per channel basis, the user must set the MAC address to zero(00 00 00 00 00 00). The channel ID is specified by the ifIndex of the upstream channel. Hence, when creating thresholds on a per channel basis, the ifIndex must be set to the ifIndex of the upstream channel (propDocsWirelessUpstream) on which the threshold is created. At the subscriber end: Thresholds can only be created on the downstream channel. Since there is only one downstream channel, thresholds cannot be created per channel ID. Hence, when a thresholds is created, the users sets the MAC address (p2mpThreshSuMacAdress) to zero(00 00 00 00 00 00). The ifIndex must be set to the ifIndex of the downstream channel (propDocsWirelessDownstream).")
_P2mpThreshSuMacAddr_Type = MacAddress
_P2mpThreshSuMacAddr_Object = MibTableColumn
p2mpThreshSuMacAddr = _P2mpThreshSuMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 1, 1, 1),
    _P2mpThreshSuMacAddr_Type()
)
p2mpThreshSuMacAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpThreshSuMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    p2mpThreshSuMacAddr.setDescription("This object is used to index this table. At the head end: When a threshold is created on a per subscriber unit basis, this object should reflect the MAC address of the subscriber unit. When a threshold is created on a per channel basis, this object must be set to zero(00 00 00 00 00 00). At the subscriber end: When creating a threshold , this object must always be set to zero (00 00 00 00 00 00).")
_P2mpThreshAttribute_Type = P2mpRadioSignalAttribute
_P2mpThreshAttribute_Object = MibTableColumn
p2mpThreshAttribute = _P2mpThreshAttribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 1, 1, 2),
    _P2mpThreshAttribute_Type()
)
p2mpThreshAttribute.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpThreshAttribute.setStatus("current")
if mibBuilder.loadTexts:
    p2mpThreshAttribute.setDescription("This represents the attribute of a radio link which needs to be thresholded. For each of these attributes, the p2mpThreshType identifies the type of change to monitor. When that threshold is exceeded a Trap with appropriate parameters will be generated.")
_P2mpThreshType_Type = CwrThreshLimitType
_P2mpThreshType_Object = MibTableColumn
p2mpThreshType = _P2mpThreshType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 1, 1, 3),
    _P2mpThreshType_Type()
)
p2mpThreshType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpThreshType.setStatus("current")
if mibBuilder.loadTexts:
    p2mpThreshType.setDescription("This object represents the kind of change that needs to be monitored for the p2mpThreshAttribute. An event is generated when the specified condition is met.")


class _P2mpThreshValue_Type(Integer32):
    """Custom type p2mpThreshValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483647, 2147483647),
    )


_P2mpThreshValue_Type.__name__ = "Integer32"
_P2mpThreshValue_Object = MibTableColumn
p2mpThreshValue = _P2mpThreshValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 1, 1, 4),
    _P2mpThreshValue_Type()
)
p2mpThreshValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpThreshValue.setStatus("current")
if mibBuilder.loadTexts:
    p2mpThreshValue.setDescription("This object represents the value to be compared against. The p2mpThreshType determines the way in which it is used. It is used as follows: if p2mpThreshType is .. highThresh : Notify if data sample exceeds the p2mpThreshValue. lowThresh : Notify if data sample recedes below the p2mpThreshValue. upChange : Notify if data sample increases by more than p2mpThreshValue. downChange : Notify if data sample decreases by more than p2mpThreshValue. upLimit : Notify if data sample crosses p2mpThreshValue while increasing in value. lowLimit : Notify if data sample crosses p2mpThreshValue while decreasing in value.")
_P2mpThreshHysteresisTime_Type = TimeInterval
_P2mpThreshHysteresisTime_Object = MibTableColumn
p2mpThreshHysteresisTime = _P2mpThreshHysteresisTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 1, 1, 5),
    _P2mpThreshHysteresisTime_Type()
)
p2mpThreshHysteresisTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpThreshHysteresisTime.setStatus("current")
if mibBuilder.loadTexts:
    p2mpThreshHysteresisTime.setDescription("When radio signals oscillate around threshold values, they potentially flood the system with notifications. This object specifies the amount of time to wait before sending an identical notification if the oscillations continue.")
_P2mpThreshLimitTime_Type = TimeInterval
_P2mpThreshLimitTime_Object = MibTableColumn
p2mpThreshLimitTime = _P2mpThreshLimitTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 1, 1, 6),
    _P2mpThreshLimitTime_Type()
)
p2mpThreshLimitTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpThreshLimitTime.setStatus("current")
if mibBuilder.loadTexts:
    p2mpThreshLimitTime.setDescription("It is desirable to know when a radio signal has stabilized. This object specifies the amount of time that the radio signal should stay below the threshold after crossing it. If it does then a 'clear' notification is sent.")
_P2mpThreshRowStatus_Type = RowStatus
_P2mpThreshRowStatus_Object = MibTableColumn
p2mpThreshRowStatus = _P2mpThreshRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 1, 1, 7),
    _P2mpThreshRowStatus_Type()
)
p2mpThreshRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpThreshRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    p2mpThreshRowStatus.setDescription("This object represents the status of this threshold entry. It may be used to create a new threshold specification. For every p2mpThreshAttribute one threshold of p2mpThreshType on one DSP may be created.")
_P2mpRfMetricsMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
p2mpRfMetricsMIBNotificationPrefix = _P2mpRfMetricsMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 2)
)
_P2mpRfMetricsMIBNotification_ObjectIdentity = ObjectIdentity
p2mpRfMetricsMIBNotification = _P2mpRfMetricsMIBNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 2, 0)
)
_P2mpRadioSnapshotGroup_ObjectIdentity = ObjectIdentity
p2mpRadioSnapshotGroup = _P2mpRadioSnapshotGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4)
)
_P2mpSnapshotCtrlTable_Object = MibTable
p2mpSnapshotCtrlTable = _P2mpSnapshotCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1)
)
if mibBuilder.loadTexts:
    p2mpSnapshotCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotCtrlTable.setDescription("This table contains information about the snapshots configured in hardware. When data is collected it will be stored in p2mpSnapDataTable. Snapshots can only be captured per DSP.")
_P2mpSnapshotCtrlEntry_Object = MibTableRow
p2mpSnapshotCtrlEntry = _P2mpSnapshotCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1, 1)
)
p2mpSnapshotCtrlEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotDspNum"),
)
if mibBuilder.loadTexts:
    p2mpSnapshotCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotCtrlEntry.setDescription("This represents one entry in the p2mpSnapshotCntrlTable It is indexed by the ifIndex of the MAC layer (propDocsWirelessMaclayer) and p2mpSnapshotDspNum.")


class _P2mpSnapshotDspNum_Type(Integer32):
    """Custom type p2mpSnapshotDspNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_P2mpSnapshotDspNum_Type.__name__ = "Integer32"
_P2mpSnapshotDspNum_Object = MibTableColumn
p2mpSnapshotDspNum = _P2mpSnapshotDspNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1, 1, 1),
    _P2mpSnapshotDspNum_Type()
)
p2mpSnapshotDspNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpSnapshotDspNum.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotDspNum.setDescription("This object represents the DSP on which the snapshot needs to be collected.")
_P2mpSnapshotType_Type = P2mpSnapshotAttribute
_P2mpSnapshotType_Object = MibTableColumn
p2mpSnapshotType = _P2mpSnapshotType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1, 1, 2),
    _P2mpSnapshotType_Type()
)
p2mpSnapshotType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpSnapshotType.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotType.setDescription("This identfies the set of radio signal attributes being monitored in this snapshot.")
_P2mpSnapshotDataScale_Type = CwrFixedPointScale
_P2mpSnapshotDataScale_Object = MibTableColumn
p2mpSnapshotDataScale = _P2mpSnapshotDataScale_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1, 1, 3),
    _P2mpSnapshotDataScale_Type()
)
p2mpSnapshotDataScale.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapshotDataScale.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotDataScale.setDescription("This variable indicates the exponent to apply to the fixed-point values in the snapshot data table.")
_P2mpSnapshotDataPrecision_Type = CwrFixedPointPrecision
_P2mpSnapshotDataPrecision_Object = MibTableColumn
p2mpSnapshotDataPrecision = _P2mpSnapshotDataPrecision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1, 1, 4),
    _P2mpSnapshotDataPrecision_Type()
)
p2mpSnapshotDataPrecision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapshotDataPrecision.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotDataPrecision.setDescription("This variable indicates the number of decimal places used for precision when interpreting the fixed-point values in the snapshot data table.")
_P2mpSnapshotOwner_Type = OwnerString
_P2mpSnapshotOwner_Object = MibTableColumn
p2mpSnapshotOwner = _P2mpSnapshotOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1, 1, 5),
    _P2mpSnapshotOwner_Type()
)
p2mpSnapshotOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpSnapshotOwner.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotOwner.setDescription("This object identifies management station that created this snapshot specification.")
_P2mpSnapshotAction_Type = CwrCollectionAction
_P2mpSnapshotAction_Object = MibTableColumn
p2mpSnapshotAction = _P2mpSnapshotAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1, 1, 6),
    _P2mpSnapshotAction_Type()
)
p2mpSnapshotAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpSnapshotAction.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotAction.setDescription("This object represents the action to be carried out on this snapshot specification. If a snapshot has been successfully captured then it must be cleared before another capture may be initiated.")
_P2mpSnapshotStatus_Type = CwrCollectionStatus
_P2mpSnapshotStatus_Object = MibTableColumn
p2mpSnapshotStatus = _P2mpSnapshotStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1, 1, 7),
    _P2mpSnapshotStatus_Type()
)
p2mpSnapshotStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapshotStatus.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotStatus.setDescription("This object represents the current status of this snapshot specification. When the status in statusInProgress none of the snapshot parameters can be configured. When the status is statusCaptured then data is available for use.")
_P2mpSnapshotRowStatus_Type = RowStatus
_P2mpSnapshotRowStatus_Object = MibTableColumn
p2mpSnapshotRowStatus = _P2mpSnapshotRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 1, 1, 8),
    _P2mpSnapshotRowStatus_Type()
)
p2mpSnapshotRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    p2mpSnapshotRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapshotRowStatus.setDescription("This object may be used to create or delete this snapshot specification.")
_P2mpSnapSummaryTable_Object = MibTable
p2mpSnapSummaryTable = _P2mpSnapSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2)
)
if mibBuilder.loadTexts:
    p2mpSnapSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapSummaryTable.setDescription("This table contains summary information for captured snapshots defined in p2mpSnapshotCtrlTable.")
_P2mpSnapSummaryEntry_Object = MibTableRow
p2mpSnapSummaryEntry = _P2mpSnapSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2, 1)
)
p2mpSnapSummaryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotDspNum"),
)
if mibBuilder.loadTexts:
    p2mpSnapSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapSummaryEntry.setDescription("This represents one entry in the p2mpSnapSummaryTable. It is indexed by the ifIndex of the MAC layer (propDocsWirelessMaclayer) and p2mpSnapshotDspNum.")


class _P2mpSnapAttr1Id_Type(Integer32):
    """Custom type p2mpSnapAttr1Id based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_P2mpSnapAttr1Id_Type.__name__ = "Integer32"
_P2mpSnapAttr1Id_Object = MibTableColumn
p2mpSnapAttr1Id = _P2mpSnapAttr1Id_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2, 1, 2),
    _P2mpSnapAttr1Id_Type()
)
p2mpSnapAttr1Id.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapAttr1Id.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapAttr1Id.setDescription("This object represents the bit in the P2mpSnapshotAttribute bitmask that identifies the first attribute value.")


class _P2mpSnapAttr1Size_Type(Integer32):
    """Custom type p2mpSnapAttr1Size based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_P2mpSnapAttr1Size_Type.__name__ = "Integer32"
_P2mpSnapAttr1Size_Object = MibTableColumn
p2mpSnapAttr1Size = _P2mpSnapAttr1Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2, 1, 3),
    _P2mpSnapAttr1Size_Type()
)
p2mpSnapAttr1Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapAttr1Size.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapAttr1Size.setDescription("This object represents the number of values captured for the snapshot p2mpSnapAttr1Id.")


class _P2mpSnapAttr2Id_Type(Integer32):
    """Custom type p2mpSnapAttr2Id based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_P2mpSnapAttr2Id_Type.__name__ = "Integer32"
_P2mpSnapAttr2Id_Object = MibTableColumn
p2mpSnapAttr2Id = _P2mpSnapAttr2Id_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2, 1, 4),
    _P2mpSnapAttr2Id_Type()
)
p2mpSnapAttr2Id.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapAttr2Id.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapAttr2Id.setDescription("This object represents the bit in the P2mpSnapshotAttribute bitmask that identifies the second attribute value.")


class _P2mpSnapAttr2Size_Type(Integer32):
    """Custom type p2mpSnapAttr2Size based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_P2mpSnapAttr2Size_Type.__name__ = "Integer32"
_P2mpSnapAttr2Size_Object = MibTableColumn
p2mpSnapAttr2Size = _P2mpSnapAttr2Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2, 1, 5),
    _P2mpSnapAttr2Size_Type()
)
p2mpSnapAttr2Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapAttr2Size.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapAttr2Size.setDescription("This object represents the number of values captured for the snapshot p2mpSnapAttr2Id.")


class _P2mpSnapAttr3Id_Type(Integer32):
    """Custom type p2mpSnapAttr3Id based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_P2mpSnapAttr3Id_Type.__name__ = "Integer32"
_P2mpSnapAttr3Id_Object = MibTableColumn
p2mpSnapAttr3Id = _P2mpSnapAttr3Id_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2, 1, 6),
    _P2mpSnapAttr3Id_Type()
)
p2mpSnapAttr3Id.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapAttr3Id.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapAttr3Id.setDescription("This object represents the bit in the P2mpSnapshotAttribute bitmask that identifies the third attribute value.")


class _P2mpSnapAttr3Size_Type(Integer32):
    """Custom type p2mpSnapAttr3Size based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_P2mpSnapAttr3Size_Type.__name__ = "Integer32"
_P2mpSnapAttr3Size_Object = MibTableColumn
p2mpSnapAttr3Size = _P2mpSnapAttr3Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2, 1, 7),
    _P2mpSnapAttr3Size_Type()
)
p2mpSnapAttr3Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapAttr3Size.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapAttr3Size.setDescription("This object represents the number of values captured for the snapshot p2mpSnapAttr3Id.")


class _P2mpSnapAttr4Id_Type(Integer32):
    """Custom type p2mpSnapAttr4Id based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_P2mpSnapAttr4Id_Type.__name__ = "Integer32"
_P2mpSnapAttr4Id_Object = MibTableColumn
p2mpSnapAttr4Id = _P2mpSnapAttr4Id_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2, 1, 8),
    _P2mpSnapAttr4Id_Type()
)
p2mpSnapAttr4Id.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapAttr4Id.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapAttr4Id.setDescription("This object represents the bit in the P2mpSnapshotAttribute bitmask that identifies the fourth attribute value.")


class _P2mpSnapAttr4Size_Type(Integer32):
    """Custom type p2mpSnapAttr4Size based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_P2mpSnapAttr4Size_Type.__name__ = "Integer32"
_P2mpSnapAttr4Size_Object = MibTableColumn
p2mpSnapAttr4Size = _P2mpSnapAttr4Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 2, 1, 9),
    _P2mpSnapAttr4Size_Type()
)
p2mpSnapAttr4Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpSnapAttr4Size.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapAttr4Size.setDescription("This object represents the number of values captured for the snapshot p2mpSnapAttr4Id.")
_P2mpSnapDataTable_Object = MibTable
p2mpSnapDataTable = _P2mpSnapDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 3)
)
if mibBuilder.loadTexts:
    p2mpSnapDataTable.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapDataTable.setDescription("This table contains snapshot values collected based on the specifications in the p2mpSnapshotCtrlTable.")
_P2mpSnapDataEntry_Object = MibTableRow
p2mpSnapDataEntry = _P2mpSnapDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 3, 1)
)
p2mpSnapDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotDspNum"),
    (0, "CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapValueIndex"),
)
if mibBuilder.loadTexts:
    p2mpSnapDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapDataEntry.setDescription("This represents one entry in the P2mpSnapDataTable. It is indexed by ifIndex of the MAC layer (propDocsWirelessMaclayer), p2mpSnapshotIndex, and p2mpSnapValueIndex. The values in this table represent real and complex numbers. If they are real numbers then p2mpRealPart contains the data and p2mpImaginaryPart is undefined.")


class _P2mpSnapValueIndex_Type(Integer32):
    """Custom type p2mpSnapValueIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_P2mpSnapValueIndex_Type.__name__ = "Integer32"
_P2mpSnapValueIndex_Object = MibTableColumn
p2mpSnapValueIndex = _P2mpSnapValueIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 3, 1, 1),
    _P2mpSnapValueIndex_Type()
)
p2mpSnapValueIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    p2mpSnapValueIndex.setStatus("current")
if mibBuilder.loadTexts:
    p2mpSnapValueIndex.setDescription("This object represents the snapshot entry value number. The hardware provides a maximum of 1024 data points for any snapshot attribute. Since we can capture a maximum of 4 attributes in a single snapshot, this object can have a maximum value of 4096 (1024 * 4).")
_P2mpRealPart_Type = CwrFixedPointValue
_P2mpRealPart_Object = MibTableColumn
p2mpRealPart = _P2mpRealPart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 3, 1, 2),
    _P2mpRealPart_Type()
)
p2mpRealPart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpRealPart.setStatus("current")
if mibBuilder.loadTexts:
    p2mpRealPart.setDescription("The data sample value. Real part.")
_P2mpImaginaryPart_Type = CwrFixedPointValue
_P2mpImaginaryPart_Object = MibTableColumn
p2mpImaginaryPart = _P2mpImaginaryPart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 4, 3, 1, 3),
    _P2mpImaginaryPart_Type()
)
p2mpImaginaryPart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    p2mpImaginaryPart.setStatus("current")
if mibBuilder.loadTexts:
    p2mpImaginaryPart.setDescription("The data sample value. Imaginary part of the attribute is represented by a complex number.")
_P2mpRadioRfConformance_ObjectIdentity = ObjectIdentity
p2mpRadioRfConformance = _P2mpRadioRfConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 5)
)
_P2mpRadioRfCompliances_ObjectIdentity = ObjectIdentity
p2mpRadioRfCompliances = _P2mpRadioRfCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 5, 1)
)
_P2mpRadioRfGroups_ObjectIdentity = ObjectIdentity
p2mpRadioRfGroups = _P2mpRadioRfGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 5, 2)
)

# Managed Objects groups

p2mpComplianceHistogramGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 5, 2, 1)
)
p2mpComplianceHistogramGroup.setObjects(
      *(("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistSize"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistSumScale"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistSumPrecision"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpStartBinValue"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpEndBinValue"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpUpdateRate"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpCollDuration"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpPeriodicSum"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistOwner"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistAction"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistStatus"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistRowStatus"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistUpdateTime"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistMin"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistMax"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpHistMean"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpValue"))
)
if mibBuilder.loadTexts:
    p2mpComplianceHistogramGroup.setStatus("current")
if mibBuilder.loadTexts:
    p2mpComplianceHistogramGroup.setDescription("Group of objects implemented in the point to multipoint wireless system for capturing histograms and snapshots of radio signal parameters on the radio interface.")

p2mpComplianceThresholdGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 5, 2, 2)
)
p2mpComplianceThresholdGroup.setObjects(
      *(("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshValue"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshHysteresisTime"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshLimitTime"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshRowStatus"))
)
if mibBuilder.loadTexts:
    p2mpComplianceThresholdGroup.setStatus("current")
if mibBuilder.loadTexts:
    p2mpComplianceThresholdGroup.setDescription("Group of objects implemented in the point to multipoint wireless system to set thresholds on the radio interface.")

p2mpComplianceTimelineGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 5, 2, 3)
)
p2mpComplianceTimelineGroup.setObjects(
      *(("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlThreshAttribute"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlThreshType"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlNumDataValues"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlDataScale"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlDataPrecision"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlSamplePeriod"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlAction"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlPostTrigBufMgmt"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlOwner"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlStatus"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlRowStatus"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlUpdateTime"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlNumValues"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlTriggerLoc"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpTlValue"))
)
if mibBuilder.loadTexts:
    p2mpComplianceTimelineGroup.setStatus("current")
if mibBuilder.loadTexts:
    p2mpComplianceTimelineGroup.setDescription("Group of objects implemented in the point to point wireless system for establishing thresholds and capturing timeline data.")

p2mpComplianceSnapshotGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 5, 2, 4)
)
p2mpComplianceSnapshotGroup.setObjects(
      *(("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotType"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotDataScale"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotDataPrecision"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotOwner"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotAction"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotStatus"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapshotRowStatus"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapAttr1Id"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapAttr1Size"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapAttr2Id"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapAttr2Size"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapAttr3Id"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapAttr3Size"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapAttr4Id"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpSnapAttr4Size"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpRealPart"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpImaginaryPart"))
)
if mibBuilder.loadTexts:
    p2mpComplianceSnapshotGroup.setStatus("current")
if mibBuilder.loadTexts:
    p2mpComplianceSnapshotGroup.setDescription("Group of objects implemented in the point to multi point wireless system for capturing snapshots of various parameters on the radio interface.")


# Notification objects

p2mpTrapThresh = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 3, 2, 0, 1)
)
p2mpTrapThresh.setObjects(
      *(("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshValue"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshHysteresisTime"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpThreshLimitTime"))
)
if mibBuilder.loadTexts:
    p2mpTrapThresh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    p2mpTrapThresh.setDescription("The radio subsystem generates this trap when a threshold crosses its specified limit. The parameters identify the following: p2mpThreshValue - The value that was crossed. p2mpThreshHysteresisTime - The specified hysteresis time p2mpThreshLimitTime - The specified limit time ")


# Notifications groups


# Agent capabilities


# Module compliance

p2mpRadioRfCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 180, 5, 1, 1)
)
p2mpRadioRfCompliance.setObjects(
      *(("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpComplianceHistogramGroup"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpComplianceThresholdGroup"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpComplianceTimelineGroup"),
        ("CISCO-WIRELESS-P2MP-RF-METRICS-MIB", "p2mpComplianceSnapshotGroup"))
)
if mibBuilder.loadTexts:
    p2mpRadioRfCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    p2mpRadioRfCompliance.setDescription("The compliance statement for devices that are Point to MultiPoint wireless interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WIRELESS-P2MP-RF-METRICS-MIB",
    **{"ciscoWirelessRfMetricsMIB": ciscoWirelessRfMetricsMIB,
       "p2mpRadioHistoryGroup": p2mpRadioHistoryGroup,
       "p2mpHistCtrlTable": p2mpHistCtrlTable,
       "p2mpHistCtrlEntry": p2mpHistCtrlEntry,
       "p2mpHistSuMacAddress": p2mpHistSuMacAddress,
       "p2mpHistClass": p2mpHistClass,
       "p2mpHistSize": p2mpHistSize,
       "p2mpHistSumScale": p2mpHistSumScale,
       "p2mpHistSumPrecision": p2mpHistSumPrecision,
       "p2mpStartBinValue": p2mpStartBinValue,
       "p2mpEndBinValue": p2mpEndBinValue,
       "p2mpCollDuration": p2mpCollDuration,
       "p2mpUpdateRate": p2mpUpdateRate,
       "p2mpPeriodicSum": p2mpPeriodicSum,
       "p2mpHistOwner": p2mpHistOwner,
       "p2mpHistAction": p2mpHistAction,
       "p2mpHistStatus": p2mpHistStatus,
       "p2mpHistRowStatus": p2mpHistRowStatus,
       "p2mpHistSummaryTable": p2mpHistSummaryTable,
       "p2mpHistSummaryEntry": p2mpHistSummaryEntry,
       "p2mpHistUpdateTime": p2mpHistUpdateTime,
       "p2mpHistMin": p2mpHistMin,
       "p2mpHistMax": p2mpHistMax,
       "p2mpHistMean": p2mpHistMean,
       "p2mpHistDataTable": p2mpHistDataTable,
       "p2mpHistDataEntry": p2mpHistDataEntry,
       "p2mpHistBinIndex": p2mpHistBinIndex,
       "p2mpValue": p2mpValue,
       "p2mpRadioTimelineGroup": p2mpRadioTimelineGroup,
       "p2mpTlCtrlTable": p2mpTlCtrlTable,
       "p2mpTlCtrlEntry": p2mpTlCtrlEntry,
       "p2mpTlSuMacAddress": p2mpTlSuMacAddress,
       "p2mpTlClass": p2mpTlClass,
       "p2mpTlThreshAttribute": p2mpTlThreshAttribute,
       "p2mpTlThreshType": p2mpTlThreshType,
       "p2mpTlNumDataValues": p2mpTlNumDataValues,
       "p2mpTlDataScale": p2mpTlDataScale,
       "p2mpTlDataPrecision": p2mpTlDataPrecision,
       "p2mpTlSamplePeriod": p2mpTlSamplePeriod,
       "p2mpTlAction": p2mpTlAction,
       "p2mpTlPostTrigBufMgmt": p2mpTlPostTrigBufMgmt,
       "p2mpTlOwner": p2mpTlOwner,
       "p2mpTlStatus": p2mpTlStatus,
       "p2mpTlRowStatus": p2mpTlRowStatus,
       "p2mpTlSummaryTable": p2mpTlSummaryTable,
       "p2mpTlSummaryEntry": p2mpTlSummaryEntry,
       "p2mpTlUpdateTime": p2mpTlUpdateTime,
       "p2mpTlNumValues": p2mpTlNumValues,
       "p2mpTlTriggerLoc": p2mpTlTriggerLoc,
       "p2mpTlDataTable": p2mpTlDataTable,
       "p2mpTlDataEntry": p2mpTlDataEntry,
       "p2mpTlValueIndex": p2mpTlValueIndex,
       "p2mpTlValue": p2mpTlValue,
       "p2mpRadioThresholdGroup": p2mpRadioThresholdGroup,
       "p2mpThresholdTable": p2mpThresholdTable,
       "p2mpThresholdEntry": p2mpThresholdEntry,
       "p2mpThreshSuMacAddr": p2mpThreshSuMacAddr,
       "p2mpThreshAttribute": p2mpThreshAttribute,
       "p2mpThreshType": p2mpThreshType,
       "p2mpThreshValue": p2mpThreshValue,
       "p2mpThreshHysteresisTime": p2mpThreshHysteresisTime,
       "p2mpThreshLimitTime": p2mpThreshLimitTime,
       "p2mpThreshRowStatus": p2mpThreshRowStatus,
       "p2mpRfMetricsMIBNotificationPrefix": p2mpRfMetricsMIBNotificationPrefix,
       "p2mpRfMetricsMIBNotification": p2mpRfMetricsMIBNotification,
       "p2mpTrapThresh": p2mpTrapThresh,
       "p2mpRadioSnapshotGroup": p2mpRadioSnapshotGroup,
       "p2mpSnapshotCtrlTable": p2mpSnapshotCtrlTable,
       "p2mpSnapshotCtrlEntry": p2mpSnapshotCtrlEntry,
       "p2mpSnapshotDspNum": p2mpSnapshotDspNum,
       "p2mpSnapshotType": p2mpSnapshotType,
       "p2mpSnapshotDataScale": p2mpSnapshotDataScale,
       "p2mpSnapshotDataPrecision": p2mpSnapshotDataPrecision,
       "p2mpSnapshotOwner": p2mpSnapshotOwner,
       "p2mpSnapshotAction": p2mpSnapshotAction,
       "p2mpSnapshotStatus": p2mpSnapshotStatus,
       "p2mpSnapshotRowStatus": p2mpSnapshotRowStatus,
       "p2mpSnapSummaryTable": p2mpSnapSummaryTable,
       "p2mpSnapSummaryEntry": p2mpSnapSummaryEntry,
       "p2mpSnapAttr1Id": p2mpSnapAttr1Id,
       "p2mpSnapAttr1Size": p2mpSnapAttr1Size,
       "p2mpSnapAttr2Id": p2mpSnapAttr2Id,
       "p2mpSnapAttr2Size": p2mpSnapAttr2Size,
       "p2mpSnapAttr3Id": p2mpSnapAttr3Id,
       "p2mpSnapAttr3Size": p2mpSnapAttr3Size,
       "p2mpSnapAttr4Id": p2mpSnapAttr4Id,
       "p2mpSnapAttr4Size": p2mpSnapAttr4Size,
       "p2mpSnapDataTable": p2mpSnapDataTable,
       "p2mpSnapDataEntry": p2mpSnapDataEntry,
       "p2mpSnapValueIndex": p2mpSnapValueIndex,
       "p2mpRealPart": p2mpRealPart,
       "p2mpImaginaryPart": p2mpImaginaryPart,
       "p2mpRadioRfConformance": p2mpRadioRfConformance,
       "p2mpRadioRfCompliances": p2mpRadioRfCompliances,
       "p2mpRadioRfCompliance": p2mpRadioRfCompliance,
       "p2mpRadioRfGroups": p2mpRadioRfGroups,
       "p2mpComplianceHistogramGroup": p2mpComplianceHistogramGroup,
       "p2mpComplianceThresholdGroup": p2mpComplianceThresholdGroup,
       "p2mpComplianceTimelineGroup": p2mpComplianceTimelineGroup,
       "p2mpComplianceSnapshotGroup": p2mpComplianceSnapshotGroup}
)
