# SNMP MIB module (CISCO-OPTICAL-OLC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OPTICAL-OLC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:36 2026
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

(InterfaceIndex,
 ifIndex,
 ifName) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "ifIndex",
    "ifName")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoOpticalOlcMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057)
)
if mibBuilder.loadTexts:
    ciscoOpticalOlcMIB.setRevisions(
        ("2022-11-03 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoOpticalOlcMIB.setLastUpdated("202212050000Z")
if mibBuilder.loadTexts:
    ciscoOpticalOlcMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoOpticalOlcMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ncs1k@cisco.com")
if mibBuilder.loadTexts:
    ciscoOpticalOlcMIB.setDescription("This MIB module defines the managed objects for optical line controller applications parameters. Max positive integer value will be displayed for NA values. Glossary: OLC : Optical Line Controller GAIN : Optical Amplifier Gain TX : Transmit RX : Receive dB : Decibel dBm : Decibel-milliwatt.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoOpticalOlcRamanTuningStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("startup", 1),
          ("disabled", 2),
          ("blocked", 3),
          ("failed", 4),
          ("measurementInProgress", 5),
          ("calculationInProgress", 6),
          ("optimizationInProgress", 7),
          ("tuned", 8))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the Raman Tuning Status. Valid values are - startup(1) : Raman-Tuning current state is in startup. disabled(2) : Raman-Tuning current state is Disabled. blocked(3) : Raman-Tuning current state is Blocked. failed(4) : Raman-Tuning current state is Failed. measurementInProgress(5) : Raman-Tuning current state is measurement in progress. calculationInProgress(6) : Raman-Tuning current state is calculation in progress. optimizationInProgress(7) : Raman-Tuning current state is optimization in progress. tuned(8) : Raman-Tuning current state is Tuned."


class CiscoOpticalOlcRamanTuningFailReason(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("measurement", 1),
          ("calculation", 2),
          ("optimization", 3))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the Raman Tuning fail reason. Valid values are - measurement(1) : Raman-Tuning has failed because of failure in measurement collection. calculation(2) : Raman-Tuning has failed because of failure in calculation. optimization(3) : Raman-Tuning has failed because of failure in optimization."


class CiscoOpticalOlcApcBlockReason(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("hw-fail", 1),
          ("edfa-shutdown", 2),
          ("apr-enabled", 3),
          ("user-disabled", 4),
          ("edfa-apr", 5),
          ("gain-estimation-in-progress", 6),
          ("band-failure", 7),
          ("partial-topology", 8),
          ("node-blocked", 9))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the Apc block reason. Valid values are - hw-fail(1) : APC is blocked due to node reporting hardware failure. edfa-shutdown(2) : APC is blocked due to EDFA shutdown on node. apr-enabled(3) : APC is blocked because of APR enabled on node. user-disabled(4) : APC is blocked because of APC disabled by user on node. edfa-apr(5) : APC is blocked because of EDFA in APR on node. gain-estimation-in-progress(6) : APC is blocked because of Gain estimation in progress on node. band-failure(7) : APC is blocked because of Band Failure. partial-topology(8) : APC is blocked because of Partial topology. node-blocked(9) : APC is blocked because of Node blocked in the domain."


class CiscoOpticalOlcPower(TextualConvention, Integer32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This value indicates the optical power value. An integer value that represents the power in 1/100ths of dB. Example: The value 800 represents a power of 8.0 dB."


class CiscoOpticalOlcGainInDb(TextualConvention, Integer32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This value represent the gain setting. An integer value that represents the gain level in 1/100ths of dB. Example: The value 800 represents an gain level of 8.0 dB."


class CiscoOpticalOlcPSDInDbm(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-4000, 2300),
    )

    if mibBuilder.loadTexts:
        description = "This value represent the power spectral density. An integer value that represents the power spectral density in 1/100ths of dBm. Example: The value 800 represents a PSD Value of 8.0 dBm per 12.5GHz."


class CiscoOpticalOlcGainEstStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("blocked", 1),
          ("disabled", 2),
          ("operational", 3),
          ("idle", 4))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the Status of Gain Estimator Application. Valid values are - blocked(1) : Gain Estimator current state is Blocked. disabled(2) : Gain Estimator current state is Disabled. operational(3) : Gain Estimator current state is Operational. idle(4 ) : Gain Estimator current state is Idle."


class CiscoOpticalOlcApcAgentDirection(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("transmit", 1),
          ("receive", 2))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the APC agent direction. Valid values are - Transmit (1) : APC agent in TX direction. Receive(2) : APC agent in RX direction"


class CiscoOpticalOlcApcInternalState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("blocked", 1),
          ("idle", 2),
          ("oor", 3),
          ("discrepancy", 4),
          ("correcting", 5),
          ("channel-startup", 6))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the APC agent internal state. Valid values are - blocked(1) : APC node is Blocked. idle (2) : APC node in Idle state. oor (3) : APC node in Out Of Range state. discrepancy (4) : APC node reporting Discrepancy. correcting (5) : APC node in Correcting state. channel-startup (6) : APC node in starting up channel."


class CiscoOpticalOlcApcManagerState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("idle", 2),
          ("blocked", 3),
          ("working", 4),
          ("enable", 5),
          ("paused", 6))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the APC manager state. Valid values are - disabled(1) : APC current state is Disabled. idle (2) : APC current state is Idle. blocked (3) : APC current state is Blocked. working (4) : APC current state is Working. enable (5) : APC current state is Enabled. paused (6) : APC current state is Paused."


class CiscoOpticalOlcBandStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("active", 2),
          ("failed", 3),
          ("recovering", 4))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the band status. Valid values are - unknown(1) : Band in Unknown status active(2) : Band in Active status failed(3) : Band in Failed status recovering(4) : Band in Recovering status"


class CiscoOpticalOlcBandPSDType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown-band-psd", 1),
          ("single-band-psd", 2),
          ("dual-band-psd", 3))
    )

    if mibBuilder.loadTexts:
        description = "This value indicates the PSD type. Valid values are - unknown-band-psd(1) : Unknown Configured PSD for Single Band single-band-psd(2) : Configured PSD for Single Band dual-band-psd(3) : Configured PSD for Dual Band "


# MIB Managed Objects in the order of their OIDs

_CiscoOpticalOlcMIBObjects_ObjectIdentity = ObjectIdentity
ciscoOpticalOlcMIBObjects = _CiscoOpticalOlcMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1)
)
_CooOlcData_ObjectIdentity = ObjectIdentity
cooOlcData = _CooOlcData_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1)
)
_CooOlcSpanLossTable_Object = MibTable
cooOlcSpanLossTable = _CooOlcSpanLossTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cooOlcSpanLossTable.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcSpanLossTable.setDescription("This table provides management information for OLC application Span Loss related attributes.")
_CooOlcSpanLossEntry_Object = MibTableRow
cooOlcSpanLossEntry = _CooOlcSpanLossEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1)
)
cooOlcSpanLossEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cooOlcSpanLossEntry.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcSpanLossEntry.setDescription("An entry containing management information on OLC span loss application related attributes.")
_CooOlcRxSpanLoss_Type = CiscoOpticalOlcPower
_CooOlcRxSpanLoss_Object = MibTableColumn
cooOlcRxSpanLoss = _CooOlcRxSpanLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 1),
    _CooOlcRxSpanLoss_Type()
)
cooOlcRxSpanLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcRxSpanLoss.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcRxSpanLoss.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcRxSpanLoss.setDescription("This object represents the receive power span loss in 1/100 dB on optical OLC.")
_CooOlcApparentRxSpanLoss_Type = CiscoOpticalOlcPower
_CooOlcApparentRxSpanLoss_Object = MibTableColumn
cooOlcApparentRxSpanLoss = _CooOlcApparentRxSpanLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 2),
    _CooOlcApparentRxSpanLoss_Type()
)
cooOlcApparentRxSpanLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcApparentRxSpanLoss.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApparentRxSpanLoss.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcApparentRxSpanLoss.setDescription("This object represents the apparent receive power span loss in 1/100 dB on optical OLC.")
_CooOlcRxSpanLossPumpsOff_Type = CiscoOpticalOlcPower
_CooOlcRxSpanLossPumpsOff_Object = MibTableColumn
cooOlcRxSpanLossPumpsOff = _CooOlcRxSpanLossPumpsOff_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 3),
    _CooOlcRxSpanLossPumpsOff_Type()
)
cooOlcRxSpanLossPumpsOff.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcRxSpanLossPumpsOff.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcRxSpanLossPumpsOff.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcRxSpanLossPumpsOff.setDescription("This object represents the receive power span loss Pumps Off in 1/100 dB on optical OLC.")
_CooOlcRxSpanLossPumpsOffTimeStamp_Type = OctetString
_CooOlcRxSpanLossPumpsOffTimeStamp_Object = MibTableColumn
cooOlcRxSpanLossPumpsOffTimeStamp = _CooOlcRxSpanLossPumpsOffTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 4),
    _CooOlcRxSpanLossPumpsOffTimeStamp_Type()
)
cooOlcRxSpanLossPumpsOffTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcRxSpanLossPumpsOffTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcRxSpanLossPumpsOffTimeStamp.setDescription("This object specifies the timestamp for Rx Spanloss Pumps Off.")
_CooOlcEstimatedRxSpanLoss_Type = CiscoOpticalOlcPower
_CooOlcEstimatedRxSpanLoss_Object = MibTableColumn
cooOlcEstimatedRxSpanLoss = _CooOlcEstimatedRxSpanLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 5),
    _CooOlcEstimatedRxSpanLoss_Type()
)
cooOlcEstimatedRxSpanLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcEstimatedRxSpanLoss.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcEstimatedRxSpanLoss.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcEstimatedRxSpanLoss.setDescription("This object represents the estimated receive span loss in 1/100 dB on optical OLC.")
_CooOlcTxSpanLoss_Type = CiscoOpticalOlcPower
_CooOlcTxSpanLoss_Object = MibTableColumn
cooOlcTxSpanLoss = _CooOlcTxSpanLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 6),
    _CooOlcTxSpanLoss_Type()
)
cooOlcTxSpanLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcTxSpanLoss.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcTxSpanLoss.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcTxSpanLoss.setDescription("This object represents the transmit span loss in 1/100 dB on optical OLC.")
_CooOlcApparentTxSpanLoss_Type = CiscoOpticalOlcPower
_CooOlcApparentTxSpanLoss_Object = MibTableColumn
cooOlcApparentTxSpanLoss = _CooOlcApparentTxSpanLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 7),
    _CooOlcApparentTxSpanLoss_Type()
)
cooOlcApparentTxSpanLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcApparentTxSpanLoss.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApparentTxSpanLoss.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcApparentTxSpanLoss.setDescription("This object represents the apparent transmit span loss in 1/100 dB on optical OLC.")
_CooOlcTxSpanLossPumpsOff_Type = CiscoOpticalOlcPower
_CooOlcTxSpanLossPumpsOff_Object = MibTableColumn
cooOlcTxSpanLossPumpsOff = _CooOlcTxSpanLossPumpsOff_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 8),
    _CooOlcTxSpanLossPumpsOff_Type()
)
cooOlcTxSpanLossPumpsOff.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcTxSpanLossPumpsOff.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcTxSpanLossPumpsOff.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcTxSpanLossPumpsOff.setDescription("This object represents the transmit span loss pumps off in 1/100 dB on optical OLC.")
_CooOlcTxSpanLossPumpsOffTimeStamp_Type = OctetString
_CooOlcTxSpanLossPumpsOffTimeStamp_Object = MibTableColumn
cooOlcTxSpanLossPumpsOffTimeStamp = _CooOlcTxSpanLossPumpsOffTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 9),
    _CooOlcTxSpanLossPumpsOffTimeStamp_Type()
)
cooOlcTxSpanLossPumpsOffTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcTxSpanLossPumpsOffTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcTxSpanLossPumpsOffTimeStamp.setDescription("This object specifies the timestamp for Tx Spanloss PumpsOff.")
_CooOlcEstimatedTxSpanLoss_Type = CiscoOpticalOlcPower
_CooOlcEstimatedTxSpanLoss_Object = MibTableColumn
cooOlcEstimatedTxSpanLoss = _CooOlcEstimatedTxSpanLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 1, 1, 10),
    _CooOlcEstimatedTxSpanLoss_Type()
)
cooOlcEstimatedTxSpanLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcEstimatedTxSpanLoss.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcEstimatedTxSpanLoss.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcEstimatedTxSpanLoss.setDescription("This object represents the estimated transmit span loss in 1/100 dB on optical OLC.")
_CooOlcRamanTuningTable_Object = MibTable
cooOlcRamanTuningTable = _CooOlcRamanTuningTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cooOlcRamanTuningTable.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcRamanTuningTable.setDescription("This table provides management information for OLC Application Raman Tuning related attributes.")
_CooOlcRamanTuningEntry_Object = MibTableRow
cooOlcRamanTuningEntry = _CooOlcRamanTuningEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 2, 1)
)
cooOlcRamanTuningEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cooOlcRamanTuningEntry.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcRamanTuningEntry.setDescription("An entry containing management information for OLC application Raman tuning related attributes.")
_CooOlcRamanTuningStatus_Type = CiscoOpticalOlcRamanTuningStatus
_CooOlcRamanTuningStatus_Object = MibTableColumn
cooOlcRamanTuningStatus = _CooOlcRamanTuningStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 2, 1, 1),
    _CooOlcRamanTuningStatus_Type()
)
cooOlcRamanTuningStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcRamanTuningStatus.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcRamanTuningStatus.setDescription("This object represents the OLC Raman Tuning Status.")


class _CooOlcRamanTuningBlockedReason_Type(DisplayString):
    """Custom type cooOlcRamanTuningBlockedReason based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CooOlcRamanTuningBlockedReason_Type.__name__ = "DisplayString"
_CooOlcRamanTuningBlockedReason_Object = MibTableColumn
cooOlcRamanTuningBlockedReason = _CooOlcRamanTuningBlockedReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 2, 1, 2),
    _CooOlcRamanTuningBlockedReason_Type()
)
cooOlcRamanTuningBlockedReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcRamanTuningBlockedReason.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcRamanTuningBlockedReason.setDescription("This object represents the OLC Raman Tuning blocked reason.")
_CooOlcRamanTuningFailedReason_Type = CiscoOpticalOlcRamanTuningFailReason
_CooOlcRamanTuningFailedReason_Object = MibTableColumn
cooOlcRamanTuningFailedReason = _CooOlcRamanTuningFailedReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 2, 1, 3),
    _CooOlcRamanTuningFailedReason_Type()
)
cooOlcRamanTuningFailedReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcRamanTuningFailedReason.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcRamanTuningFailedReason.setDescription("This object represents the OLC Raman Tuning fail reason.")
_CooOlcTuningCompleteTimeStamp_Type = OctetString
_CooOlcTuningCompleteTimeStamp_Object = MibTableColumn
cooOlcTuningCompleteTimeStamp = _CooOlcTuningCompleteTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 2, 1, 4),
    _CooOlcTuningCompleteTimeStamp_Type()
)
cooOlcTuningCompleteTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcTuningCompleteTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcTuningCompleteTimeStamp.setDescription("This object represents the OLC Raman Tuning Complete timestamp.")
_CooOlcEstimatedMaxPossibleGain_Type = CiscoOpticalOlcGainInDb
_CooOlcEstimatedMaxPossibleGain_Object = MibTableColumn
cooOlcEstimatedMaxPossibleGain = _CooOlcEstimatedMaxPossibleGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 2, 1, 5),
    _CooOlcEstimatedMaxPossibleGain_Type()
)
cooOlcEstimatedMaxPossibleGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcEstimatedMaxPossibleGain.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcEstimatedMaxPossibleGain.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcEstimatedMaxPossibleGain.setDescription("This object represents the estimated maximum possible GAIN in 1/100 dB.")
_CooOlcRamanGainTarget_Type = CiscoOpticalOlcGainInDb
_CooOlcRamanGainTarget_Object = MibTableColumn
cooOlcRamanGainTarget = _CooOlcRamanGainTarget_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 2, 1, 6),
    _CooOlcRamanGainTarget_Type()
)
cooOlcRamanGainTarget.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcRamanGainTarget.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcRamanGainTarget.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcRamanGainTarget.setDescription("This object represents the GAIN target in 1/100 dB.")
_CooOlcGainAchievedOnTuningComplete_Type = CiscoOpticalOlcGainInDb
_CooOlcGainAchievedOnTuningComplete_Object = MibTableColumn
cooOlcGainAchievedOnTuningComplete = _CooOlcGainAchievedOnTuningComplete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 2, 1, 7),
    _CooOlcGainAchievedOnTuningComplete_Type()
)
cooOlcGainAchievedOnTuningComplete.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcGainAchievedOnTuningComplete.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcGainAchievedOnTuningComplete.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcGainAchievedOnTuningComplete.setDescription("This object represents the achieved target in 1/100 dBm.")
_CooOlcGainEstimatorTable_Object = MibTable
cooOlcGainEstimatorTable = _CooOlcGainEstimatorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cooOlcGainEstimatorTable.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcGainEstimatorTable.setDescription("This table provides management information for OLC Gain Estimator related attributes.")
_CooOlcGainEstimatorEntry_Object = MibTableRow
cooOlcGainEstimatorEntry = _CooOlcGainEstimatorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3, 1)
)
cooOlcGainEstimatorEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cooOlcGainEstimatorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcGainEstimatorEntry.setDescription("An entry containing management information of OLC optical layer gain estimator related attributes.")
_CooOlcEgressGainEstStatus_Type = CiscoOpticalOlcGainEstStatus
_CooOlcEgressGainEstStatus_Object = MibTableColumn
cooOlcEgressGainEstStatus = _CooOlcEgressGainEstStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3, 1, 1),
    _CooOlcEgressGainEstStatus_Type()
)
cooOlcEgressGainEstStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcEgressGainEstStatus.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcEgressGainEstStatus.setDescription("This object represents the OLC Egress Gain Estimator status.")
_CooOlcEgressEstimatedGain_Type = CiscoOpticalOlcGainInDb
_CooOlcEgressEstimatedGain_Object = MibTableColumn
cooOlcEgressEstimatedGain = _CooOlcEgressEstimatedGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3, 1, 2),
    _CooOlcEgressEstimatedGain_Type()
)
cooOlcEgressEstimatedGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcEgressEstimatedGain.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcEgressEstimatedGain.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcEgressEstimatedGain.setDescription("This object represents the Egress Estimated GAIN in 1/100 dB.")
_CooOlcEgressEstimatedGainMode_Type = OctetString
_CooOlcEgressEstimatedGainMode_Object = MibTableColumn
cooOlcEgressEstimatedGainMode = _CooOlcEgressEstimatedGainMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3, 1, 3),
    _CooOlcEgressEstimatedGainMode_Type()
)
cooOlcEgressEstimatedGainMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcEgressEstimatedGainMode.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcEgressEstimatedGainMode.setDescription("This object represents the OLC Egress Gain Estimator mode.")
_CooOlcEgressGainEstTimeStamp_Type = OctetString
_CooOlcEgressGainEstTimeStamp_Object = MibTableColumn
cooOlcEgressGainEstTimeStamp = _CooOlcEgressGainEstTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3, 1, 4),
    _CooOlcEgressGainEstTimeStamp_Type()
)
cooOlcEgressGainEstTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcEgressGainEstTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcEgressGainEstTimeStamp.setDescription("This object represents the OLC Egress Gain Estimation timestamp.")
_CooOlcIngressGainEstStatus_Type = CiscoOpticalOlcGainEstStatus
_CooOlcIngressGainEstStatus_Object = MibTableColumn
cooOlcIngressGainEstStatus = _CooOlcIngressGainEstStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3, 1, 5),
    _CooOlcIngressGainEstStatus_Type()
)
cooOlcIngressGainEstStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcIngressGainEstStatus.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcIngressGainEstStatus.setDescription("This object represents the OLC Ingress Gain Estimator status.")
_CooOlcIngressEstimatedGain_Type = CiscoOpticalOlcGainInDb
_CooOlcIngressEstimatedGain_Object = MibTableColumn
cooOlcIngressEstimatedGain = _CooOlcIngressEstimatedGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3, 1, 6),
    _CooOlcIngressEstimatedGain_Type()
)
cooOlcIngressEstimatedGain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcIngressEstimatedGain.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcIngressEstimatedGain.setUnits("1/100 dB")
if mibBuilder.loadTexts:
    cooOlcIngressEstimatedGain.setDescription("This object represents the Ingress Estimated GAIN in 1/100 dB.")
_CooOlcIngressEstimatedGainMode_Type = OctetString
_CooOlcIngressEstimatedGainMode_Object = MibTableColumn
cooOlcIngressEstimatedGainMode = _CooOlcIngressEstimatedGainMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3, 1, 7),
    _CooOlcIngressEstimatedGainMode_Type()
)
cooOlcIngressEstimatedGainMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcIngressEstimatedGainMode.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcIngressEstimatedGainMode.setDescription("This object represents the OLC Ingress Gain Estimator mode.")
_CooOlcIngressGainEstTimeStamp_Type = OctetString
_CooOlcIngressGainEstTimeStamp_Object = MibTableColumn
cooOlcIngressGainEstTimeStamp = _CooOlcIngressGainEstTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 3, 1, 8),
    _CooOlcIngressGainEstTimeStamp_Type()
)
cooOlcIngressGainEstTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcIngressGainEstTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcIngressGainEstTimeStamp.setDescription("This object represents the OLC Ingress Gain Estimation timestamp.")
_CooOlcApcTable_Object = MibTable
cooOlcApcTable = _CooOlcApcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cooOlcApcTable.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcTable.setDescription("This table provides management information for OLC APC information related attributes.")
_CooOlcApcEntry_Object = MibTableRow
cooOlcApcEntry = _CooOlcApcEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1)
)
cooOlcApcEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OPTICAL-OLC-MIB", "cooOlcApcAgentDirection"),
)
if mibBuilder.loadTexts:
    cooOlcApcEntry.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcEntry.setDescription("An entry containing management information on OLC optical layer APC Application related attributes.")
_CooOlcApcAgentDirection_Type = CiscoOpticalOlcApcAgentDirection
_CooOlcApcAgentDirection_Object = MibTableColumn
cooOlcApcAgentDirection = _CooOlcApcAgentDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1, 1),
    _CooOlcApcAgentDirection_Type()
)
cooOlcApcAgentDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cooOlcApcAgentDirection.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcAgentDirection.setDescription("This object represents the APC regulation info direction (TX/RX).")
_CooOlcApcDomainManager_Type = IpAddress
_CooOlcApcDomainManager_Object = MibTableColumn
cooOlcApcDomainManager = _CooOlcApcDomainManager_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1, 2),
    _CooOlcApcDomainManager_Type()
)
cooOlcApcDomainManager.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcApcDomainManager.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcDomainManager.setDescription("This object represents the APC Domain manager Router ID.")
_CooOlcApcDomainManagerState_Type = CiscoOpticalOlcApcManagerState
_CooOlcApcDomainManagerState_Object = MibTableColumn
cooOlcApcDomainManagerState = _CooOlcApcDomainManagerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1, 3),
    _CooOlcApcDomainManagerState_Type()
)
cooOlcApcDomainManagerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcApcDomainManagerState.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcDomainManagerState.setDescription("This object represents the APC manager state.")
_CooOlcApcDomainManagerBlockedReason_Type = CiscoOpticalOlcApcBlockReason
_CooOlcApcDomainManagerBlockedReason_Object = MibTableColumn
cooOlcApcDomainManagerBlockedReason = _CooOlcApcDomainManagerBlockedReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1, 4),
    _CooOlcApcDomainManagerBlockedReason_Type()
)
cooOlcApcDomainManagerBlockedReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcApcDomainManagerBlockedReason.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcDomainManagerBlockedReason.setDescription("This object represents the APC Domain manager block reason.")
_CooOlcApcInternalState_Type = CiscoOpticalOlcApcInternalState
_CooOlcApcInternalState_Object = MibTableColumn
cooOlcApcInternalState = _CooOlcApcInternalState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1, 5),
    _CooOlcApcInternalState_Type()
)
cooOlcApcInternalState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcApcInternalState.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcInternalState.setDescription("This object represents the APC agent internal state.")
_CooOlcApcBlockedReason_Type = CiscoOpticalOlcApcBlockReason
_CooOlcApcBlockedReason_Object = MibTableColumn
cooOlcApcBlockedReason = _CooOlcApcBlockedReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1, 6),
    _CooOlcApcBlockedReason_Type()
)
cooOlcApcBlockedReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcApcBlockedReason.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcBlockedReason.setDescription("This object represents the APC block reason.")
_CooOlcApcPsdMin_Type = CiscoOpticalOlcPSDInDbm
_CooOlcApcPsdMin_Object = MibTableColumn
cooOlcApcPsdMin = _CooOlcApcPsdMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1, 7),
    _CooOlcApcPsdMin_Type()
)
cooOlcApcPsdMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcApcPsdMin.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcPsdMin.setDescription("This object represents the APC agent PSD minimum value (dBm/12.5 GHz).")
_CooOlcApcGainRange_Type = OctetString
_CooOlcApcGainRange_Object = MibTableColumn
cooOlcApcGainRange = _CooOlcApcGainRange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1, 8),
    _CooOlcApcGainRange_Type()
)
cooOlcApcGainRange.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cooOlcApcGainRange.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcGainRange.setDescription("This object represents the APC agent Gain range configured.")
_CooOlcApcLastCorrectionTimeStamp_Type = OctetString
_CooOlcApcLastCorrectionTimeStamp_Object = MibTableColumn
cooOlcApcLastCorrectionTimeStamp = _CooOlcApcLastCorrectionTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 4, 1, 9),
    _CooOlcApcLastCorrectionTimeStamp_Type()
)
cooOlcApcLastCorrectionTimeStamp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cooOlcApcLastCorrectionTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcApcLastCorrectionTimeStamp.setDescription("This object represents the TimeStamp for last correction by APC.")
_CooOlcNeighbourTable_Object = MibTable
cooOlcNeighbourTable = _CooOlcNeighbourTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cooOlcNeighbourTable.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcNeighbourTable.setDescription("This table provides management information for Neighbour related attributes.")
_CooOlcNeighbourEntry_Object = MibTableRow
cooOlcNeighbourEntry = _CooOlcNeighbourEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 5, 1)
)
cooOlcNeighbourEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cooOlcNeighbourEntry.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcNeighbourEntry.setDescription("An entry containing management information on OLC optical layer neighbour information.")
_CooOlcNbrIpAddr_Type = IpAddress
_CooOlcNbrIpAddr_Object = MibTableColumn
cooOlcNbrIpAddr = _CooOlcNbrIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 5, 1, 1),
    _CooOlcNbrIpAddr_Type()
)
cooOlcNbrIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcNbrIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcNbrIpAddr.setDescription("This object represents the neighbour IP address.")
_CooOlcNbrInterface_Type = InterfaceIndex
_CooOlcNbrInterface_Object = MibTableColumn
cooOlcNbrInterface = _CooOlcNbrInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 5, 1, 2),
    _CooOlcNbrInterface_Type()
)
cooOlcNbrInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcNbrInterface.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcNbrInterface.setDescription("This object represents the neighbour interface name.")
_CooOlcPartnerTable_Object = MibTable
cooOlcPartnerTable = _CooOlcPartnerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 6)
)
if mibBuilder.loadTexts:
    cooOlcPartnerTable.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcPartnerTable.setDescription("This table provides management information for Partner related attributes.")
_CooOlcPartnerEntry_Object = MibTableRow
cooOlcPartnerEntry = _CooOlcPartnerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 6, 1)
)
cooOlcPartnerEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cooOlcPartnerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcPartnerEntry.setDescription("An entry containing management information on OLC optical layer partner information.")
_CooOlcPartnerIpAddr_Type = IpAddress
_CooOlcPartnerIpAddr_Object = MibTableColumn
cooOlcPartnerIpAddr = _CooOlcPartnerIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 6, 1, 1),
    _CooOlcPartnerIpAddr_Type()
)
cooOlcPartnerIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcPartnerIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcPartnerIpAddr.setDescription("This object represents the partner IP address.")
_CooOlcPartnerInterface_Type = OctetString
_CooOlcPartnerInterface_Object = MibTableColumn
cooOlcPartnerInterface = _CooOlcPartnerInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 6, 1, 2),
    _CooOlcPartnerInterface_Type()
)
cooOlcPartnerInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcPartnerInterface.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcPartnerInterface.setDescription("This object represents the partner interface name.")
_CooOlcPartnerBandLossTable_Object = MibTable
cooOlcPartnerBandLossTable = _CooOlcPartnerBandLossTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 7)
)
if mibBuilder.loadTexts:
    cooOlcPartnerBandLossTable.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcPartnerBandLossTable.setDescription("This table provides management information for OLC Partner Band Loss information related attributes.")
_CooOlcPartnerBandLossEntry_Object = MibTableRow
cooOlcPartnerBandLossEntry = _CooOlcPartnerBandLossEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 7, 1)
)
cooOlcPartnerBandLossEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cooOlcPartnerBandLossEntry.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcPartnerBandLossEntry.setDescription("An entry containing management information on OLC optical layer partner band loss related attributes.")
_CooOlcPathLoss_Type = CiscoOpticalOlcPower
_CooOlcPathLoss_Object = MibTableColumn
cooOlcPathLoss = _CooOlcPathLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 7, 1, 1),
    _CooOlcPathLoss_Type()
)
cooOlcPathLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcPathLoss.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcPathLoss.setDescription("This object represents the OLC Partner Path Loss in 1/100 dB.")
_CooOlcPatchcordLoss_Type = CiscoOpticalOlcPower
_CooOlcPatchcordLoss_Object = MibTableColumn
cooOlcPatchcordLoss = _CooOlcPatchcordLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 7, 1, 2),
    _CooOlcPatchcordLoss_Type()
)
cooOlcPatchcordLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcPatchcordLoss.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcPatchcordLoss.setDescription("This object represents the OLC Partner Patchcord Loss in 1/100 dB.")
_CooOlcLossMeasurementTimeStamp_Type = OctetString
_CooOlcLossMeasurementTimeStamp_Object = MibTableColumn
cooOlcLossMeasurementTimeStamp = _CooOlcLossMeasurementTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 7, 1, 3),
    _CooOlcLossMeasurementTimeStamp_Type()
)
cooOlcLossMeasurementTimeStamp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cooOlcLossMeasurementTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcLossMeasurementTimeStamp.setDescription("This object represents the TimeStamp of Path and Patchord losses calculation.")
_CooOlcBandStatusTable_Object = MibTable
cooOlcBandStatusTable = _CooOlcBandStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 8)
)
if mibBuilder.loadTexts:
    cooOlcBandStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcBandStatusTable.setDescription("This table provides management information for OLC Band Status information related attributes.")
_CooOlcBandStatusEntry_Object = MibTableRow
cooOlcBandStatusEntry = _CooOlcBandStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 8, 1)
)
cooOlcBandStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-OPTICAL-OLC-MIB", "cooOlcNodeNum"),
)
if mibBuilder.loadTexts:
    cooOlcBandStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcBandStatusEntry.setDescription("An entry containing management information on OLC optical layer band status attributes.")
_CooOlcNodeNum_Type = Integer32
_CooOlcNodeNum_Object = MibTableColumn
cooOlcNodeNum = _CooOlcNodeNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 8, 1, 1),
    _CooOlcNodeNum_Type()
)
cooOlcNodeNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cooOlcNodeNum.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcNodeNum.setDescription("This object represents Olc Node RID number.")
_CooOlcNodeRID_Type = IpAddress
_CooOlcNodeRID_Object = MibTableColumn
cooOlcNodeRID = _CooOlcNodeRID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 8, 1, 2),
    _CooOlcNodeRID_Type()
)
cooOlcNodeRID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcNodeRID.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcNodeRID.setDescription("This object represents OSPF RID IP address.")
_CooOlcBandStatus_Type = CiscoOpticalOlcBandStatus
_CooOlcBandStatus_Object = MibTableColumn
cooOlcBandStatus = _CooOlcBandStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 8, 1, 3),
    _CooOlcBandStatus_Type()
)
cooOlcBandStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcBandStatus.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcBandStatus.setDescription("This object represents the Band Status.")
_CooOlcBandPSD_Type = CiscoOpticalOlcBandPSDType
_CooOlcBandPSD_Object = MibTableColumn
cooOlcBandPSD = _CooOlcBandPSD_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 1057, 1, 1, 8, 1, 4),
    _CooOlcBandPSD_Type()
)
cooOlcBandPSD.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cooOlcBandPSD.setStatus("current")
if mibBuilder.loadTexts:
    cooOlcBandPSD.setDescription("This object represents the Band PSD Type.")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OPTICAL-OLC-MIB",
    **{"CiscoOpticalOlcRamanTuningStatus": CiscoOpticalOlcRamanTuningStatus,
       "CiscoOpticalOlcRamanTuningFailReason": CiscoOpticalOlcRamanTuningFailReason,
       "CiscoOpticalOlcApcBlockReason": CiscoOpticalOlcApcBlockReason,
       "CiscoOpticalOlcPower": CiscoOpticalOlcPower,
       "CiscoOpticalOlcGainInDb": CiscoOpticalOlcGainInDb,
       "CiscoOpticalOlcPSDInDbm": CiscoOpticalOlcPSDInDbm,
       "CiscoOpticalOlcGainEstStatus": CiscoOpticalOlcGainEstStatus,
       "CiscoOpticalOlcApcAgentDirection": CiscoOpticalOlcApcAgentDirection,
       "CiscoOpticalOlcApcInternalState": CiscoOpticalOlcApcInternalState,
       "CiscoOpticalOlcApcManagerState": CiscoOpticalOlcApcManagerState,
       "CiscoOpticalOlcBandStatus": CiscoOpticalOlcBandStatus,
       "CiscoOpticalOlcBandPSDType": CiscoOpticalOlcBandPSDType,
       "ciscoOpticalOlcMIB": ciscoOpticalOlcMIB,
       "ciscoOpticalOlcMIBObjects": ciscoOpticalOlcMIBObjects,
       "cooOlcData": cooOlcData,
       "cooOlcSpanLossTable": cooOlcSpanLossTable,
       "cooOlcSpanLossEntry": cooOlcSpanLossEntry,
       "cooOlcRxSpanLoss": cooOlcRxSpanLoss,
       "cooOlcApparentRxSpanLoss": cooOlcApparentRxSpanLoss,
       "cooOlcRxSpanLossPumpsOff": cooOlcRxSpanLossPumpsOff,
       "cooOlcRxSpanLossPumpsOffTimeStamp": cooOlcRxSpanLossPumpsOffTimeStamp,
       "cooOlcEstimatedRxSpanLoss": cooOlcEstimatedRxSpanLoss,
       "cooOlcTxSpanLoss": cooOlcTxSpanLoss,
       "cooOlcApparentTxSpanLoss": cooOlcApparentTxSpanLoss,
       "cooOlcTxSpanLossPumpsOff": cooOlcTxSpanLossPumpsOff,
       "cooOlcTxSpanLossPumpsOffTimeStamp": cooOlcTxSpanLossPumpsOffTimeStamp,
       "cooOlcEstimatedTxSpanLoss": cooOlcEstimatedTxSpanLoss,
       "cooOlcRamanTuningTable": cooOlcRamanTuningTable,
       "cooOlcRamanTuningEntry": cooOlcRamanTuningEntry,
       "cooOlcRamanTuningStatus": cooOlcRamanTuningStatus,
       "cooOlcRamanTuningBlockedReason": cooOlcRamanTuningBlockedReason,
       "cooOlcRamanTuningFailedReason": cooOlcRamanTuningFailedReason,
       "cooOlcTuningCompleteTimeStamp": cooOlcTuningCompleteTimeStamp,
       "cooOlcEstimatedMaxPossibleGain": cooOlcEstimatedMaxPossibleGain,
       "cooOlcRamanGainTarget": cooOlcRamanGainTarget,
       "cooOlcGainAchievedOnTuningComplete": cooOlcGainAchievedOnTuningComplete,
       "cooOlcGainEstimatorTable": cooOlcGainEstimatorTable,
       "cooOlcGainEstimatorEntry": cooOlcGainEstimatorEntry,
       "cooOlcEgressGainEstStatus": cooOlcEgressGainEstStatus,
       "cooOlcEgressEstimatedGain": cooOlcEgressEstimatedGain,
       "cooOlcEgressEstimatedGainMode": cooOlcEgressEstimatedGainMode,
       "cooOlcEgressGainEstTimeStamp": cooOlcEgressGainEstTimeStamp,
       "cooOlcIngressGainEstStatus": cooOlcIngressGainEstStatus,
       "cooOlcIngressEstimatedGain": cooOlcIngressEstimatedGain,
       "cooOlcIngressEstimatedGainMode": cooOlcIngressEstimatedGainMode,
       "cooOlcIngressGainEstTimeStamp": cooOlcIngressGainEstTimeStamp,
       "cooOlcApcTable": cooOlcApcTable,
       "cooOlcApcEntry": cooOlcApcEntry,
       "cooOlcApcAgentDirection": cooOlcApcAgentDirection,
       "cooOlcApcDomainManager": cooOlcApcDomainManager,
       "cooOlcApcDomainManagerState": cooOlcApcDomainManagerState,
       "cooOlcApcDomainManagerBlockedReason": cooOlcApcDomainManagerBlockedReason,
       "cooOlcApcInternalState": cooOlcApcInternalState,
       "cooOlcApcBlockedReason": cooOlcApcBlockedReason,
       "cooOlcApcPsdMin": cooOlcApcPsdMin,
       "cooOlcApcGainRange": cooOlcApcGainRange,
       "cooOlcApcLastCorrectionTimeStamp": cooOlcApcLastCorrectionTimeStamp,
       "cooOlcNeighbourTable": cooOlcNeighbourTable,
       "cooOlcNeighbourEntry": cooOlcNeighbourEntry,
       "cooOlcNbrIpAddr": cooOlcNbrIpAddr,
       "cooOlcNbrInterface": cooOlcNbrInterface,
       "cooOlcPartnerTable": cooOlcPartnerTable,
       "cooOlcPartnerEntry": cooOlcPartnerEntry,
       "cooOlcPartnerIpAddr": cooOlcPartnerIpAddr,
       "cooOlcPartnerInterface": cooOlcPartnerInterface,
       "cooOlcPartnerBandLossTable": cooOlcPartnerBandLossTable,
       "cooOlcPartnerBandLossEntry": cooOlcPartnerBandLossEntry,
       "cooOlcPathLoss": cooOlcPathLoss,
       "cooOlcPatchcordLoss": cooOlcPatchcordLoss,
       "cooOlcLossMeasurementTimeStamp": cooOlcLossMeasurementTimeStamp,
       "cooOlcBandStatusTable": cooOlcBandStatusTable,
       "cooOlcBandStatusEntry": cooOlcBandStatusEntry,
       "cooOlcNodeNum": cooOlcNodeNum,
       "cooOlcNodeRID": cooOlcNodeRID,
       "cooOlcBandStatus": cooOlcBandStatus,
       "cooOlcBandPSD": cooOlcBandPSD}
)
