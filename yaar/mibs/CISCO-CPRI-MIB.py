# SNMP MIB module (CISCO-CPRI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CPRI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:11 2026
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

(ifIndex,
 ifName) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex",
    "ifName")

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
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoCpriMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999)
)
if mibBuilder.loadTexts:
    ciscoCpriMIB.setRevisions(
        ("2020-09-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCpriMIB.setLastUpdated("202009100000Z")
if mibBuilder.loadTexts:
    ciscoCpriMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCpriMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-<list>@cisco.com")
if mibBuilder.loadTexts:
    ciscoCpriMIB.setDescription("This MIB module defines the managed objects for physical layer characteristics of cpri interfaces and performance statistics objects for protocol specific counters in falidae devices. Glossary: TX : Transmit RX : Receive ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCpriMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoCpriMIBNotifs = _CiscoCpriMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 0)
)
_CiscoCpriMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCpriMIBObjects = _CiscoCpriMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1)
)
_CoiCpriController_ObjectIdentity = ObjectIdentity
coiCpriController = _CoiCpriController_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1)
)
_CoiCpriControllerTable_Object = MibTable
coiCpriControllerTable = _CoiCpriControllerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1)
)
if mibBuilder.loadTexts:
    coiCpriControllerTable.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerTable.setDescription("This table provides management information for cpri layer related attributes of interfaces with an ifType of cpri")
_CoiCpriControllerEntry_Object = MibTableRow
coiCpriControllerEntry = _CoiCpriControllerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1)
)
coiCpriControllerEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coiCpriControllerEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerEntry.setDescription("An entry containing management information on cpri layer related attributes of interfaces with an ifType cpri. Entries are created by the feature when a new interface is added. Entries are deleted by the agent when an interface is removed.")


class _CoiCpriControllerSupportedRateList_Type(Bits):
    """Custom type coiCpriControllerSupportedRateList based on Bits"""
    namedValues = NamedValues(
        *(("rate614Mbps", 0),
          ("rate1228Mbps", 1),
          ("rate2457Mbps", 2),
          ("rate3072Mbps", 3),
          ("rate4915Mbps", 4),
          ("rate6144Mbps", 5),
          ("rate9830Mbps", 6),
          ("rate8110Mbps", 7),
          ("rate10137Mbps", 8),
          ("rate12165Mbps", 9),
          ("rate24330Mbps", 10))
    )

_CoiCpriControllerSupportedRateList_Type.__name__ = "Bits"
_CoiCpriControllerSupportedRateList_Object = MibTableColumn
coiCpriControllerSupportedRateList = _CoiCpriControllerSupportedRateList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 1),
    _CoiCpriControllerSupportedRateList_Type()
)
coiCpriControllerSupportedRateList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriControllerSupportedRateList.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerSupportedRateList.setDescription("This object gives the current supported rate list of the cpri controller, valid values are : rate614Mbps(0): CPRI option 1 - 614 Mbps rate1228Mbps(1): CPRI option 2 - 1228 Mbps rate2457Mbps(2): CPRI option 3 - 2457 Mbps rate3072Mbps(3): CPRI option 4 - 3072 Mbps rate4915Mbps(4): CPRI option 5 - 4915 Mbps rate6144Mbps(5): CPRI option 6 - 6144 Mbps rate9830Mbps(6): CPRI option 7 - 9830 Mbps rate8110Mbps(7): CPRI option 7A - 8110 Mbps rate10137Mbps(8): CPRI option 8 - 10137 Mbps rate12165Mbps(9): CPRI option 9 - 12165 Mbps rate24330Mbps(10): CPRI option 10 - 24330 Mbps ")


class _CoiCpriControllerConfiguredRateList_Type(Bits):
    """Custom type coiCpriControllerConfiguredRateList based on Bits"""
    namedValues = NamedValues(
        *(("rate614Mbps", 0),
          ("rate1228Mbps", 1),
          ("rate2457Mbps", 2),
          ("rate3072Mbps", 3),
          ("rate4915Mbps", 4),
          ("rate6144Mbps", 5),
          ("rate9830Mbps", 6),
          ("rate8110Mbps", 7),
          ("rate10137Mbps", 8),
          ("rate12165Mbps", 9),
          ("rate24330Mbps", 10))
    )

_CoiCpriControllerConfiguredRateList_Type.__name__ = "Bits"
_CoiCpriControllerConfiguredRateList_Object = MibTableColumn
coiCpriControllerConfiguredRateList = _CoiCpriControllerConfiguredRateList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 2),
    _CoiCpriControllerConfiguredRateList_Type()
)
coiCpriControllerConfiguredRateList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriControllerConfiguredRateList.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerConfiguredRateList.setDescription("This object gives the current configured rate list of the cpri controller. Maximum 4 values can be configured at a time on a port. Valid values are : rate614Mbps(0): CPRI option 1 - 614 Mbps rate1228Mbps(1): CPRI option 2 - 1228 Mbps rate2457Mbps(2): CPRI option 3 - 2457 Mbps rate3072Mbps(3): CPRI option 4 - 3072 Mbps rate4915Mbps(4): CPRI option 5 - 4915 Mbps rate6144Mbps(5): CPRI option 6 - 6144 Mbps rate9830Mbps(6): CPRI option 7 - 9830 Mbps rate8110Mbps(7): CPRI option 7A - 8110 Mbps rate10137Mbps(8): CPRI option 8 - 10137 Mbps rate12165Mbps(9): CPRI option 9 - 12165 Mbps rate24330Mbps(10): CPRI option 10 - 24330 Mbps ")


class _CoiCpriControllerNegotiatedRate_Type(Integer32):
    """Custom type coiCpriControllerNegotiatedRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11)
        )
    )
    namedValues = NamedValues(
        *(("rateNone", 0),
          ("rate614Mbps", 1),
          ("rate1228Mbps", 2),
          ("rate2457Mbps", 3),
          ("rate3072Mbps", 4),
          ("rate4915Mbps", 5),
          ("rate6144Mbps", 6),
          ("rate9830Mbps", 7),
          ("rate8110Mbps", 8),
          ("rate10137Mbps", 9),
          ("rate12165Mbps", 10),
          ("rate24330Mbps", 11))
    )


_CoiCpriControllerNegotiatedRate_Type.__name__ = "Integer32"
_CoiCpriControllerNegotiatedRate_Object = MibTableColumn
coiCpriControllerNegotiatedRate = _CoiCpriControllerNegotiatedRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 3),
    _CoiCpriControllerNegotiatedRate_Type()
)
coiCpriControllerNegotiatedRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriControllerNegotiatedRate.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerNegotiatedRate.setDescription("This object gives the current negotiated rate of the cpri controller, valid values are - rateNone(0): No valid negotiated rate rate614Mbps(1): The negotiated rate is 614 Mbps rate1228Mbps(2): The negotiated rate is 1228 Mbps rate2457Mbps(3): The negotiated rate is 2457 Mbps rate3072Mbps(4): The negotiated rate is 3072 Mbps rate4915Mbps(5): The negotiated rate is 4915 Mbps rate6144Mbps(6): The negotiated rate is 6144 Mbps rate9830Mbps(7): The negotiated rate is 9830 Mbps rate8110Mbps(8): The negotiated rate is 8110 Mbps rate10137Mbps(9): The negotiated rate is 10137 Mbps rate12165Mbps(10): The negotiated rate is 12165 Mbps rate24330Mbps(11): The negotiated rate is 24330 Mbps ")


class _CoiCpriControllerPortRole_Type(Integer32):
    """Custom type coiCpriControllerPortRole based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("slave", 0),
          ("master", 1))
    )


_CoiCpriControllerPortRole_Type.__name__ = "Integer32"
_CoiCpriControllerPortRole_Object = MibTableColumn
coiCpriControllerPortRole = _CoiCpriControllerPortRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 4),
    _CoiCpriControllerPortRole_Type()
)
coiCpriControllerPortRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriControllerPortRole.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerPortRole.setDescription("This object gives the role of the cpri controller, valid values are - slave(0): The port mode is slave master(1): The port mode is master ")
_CoiCpriControllerL1StartupTimer_Type = Unsigned32
_CoiCpriControllerL1StartupTimer_Object = MibTableColumn
coiCpriControllerL1StartupTimer = _CoiCpriControllerL1StartupTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 5),
    _CoiCpriControllerL1StartupTimer_Type()
)
coiCpriControllerL1StartupTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriControllerL1StartupTimer.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerL1StartupTimer.setDescription("This object is gives the L1 Startup Timer value of the cpri controller (in terms of milliseconds). ")


class _CoiCpriControllerAdminStatus_Type(Integer32):
    """Custom type coiCpriControllerAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("down", 0),
          ("up", 1))
    )


_CoiCpriControllerAdminStatus_Type.__name__ = "Integer32"
_CoiCpriControllerAdminStatus_Object = MibTableColumn
coiCpriControllerAdminStatus = _CoiCpriControllerAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 6),
    _CoiCpriControllerAdminStatus_Type()
)
coiCpriControllerAdminStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriControllerAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerAdminStatus.setDescription("This object gives the administration status of the cpri interfaces. when it is set to down(0), it results in Tx being stopped and there should be corresponding change in coiCpriControllerOperStatus. Valid values are : down(0): The controller is in down state. up(1): The controller is in up state")


class _CoiCpriControllerOperStatus_Type(Integer32):
    """Custom type coiCpriControllerOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("down", 0),
          ("up", 1))
    )


_CoiCpriControllerOperStatus_Type.__name__ = "Integer32"
_CoiCpriControllerOperStatus_Object = MibTableColumn
coiCpriControllerOperStatus = _CoiCpriControllerOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 7),
    _CoiCpriControllerOperStatus_Type()
)
coiCpriControllerOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriControllerOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerOperStatus.setDescription("This object gives the current operational state of the cpri controller, valid values are - down(0): The controller is in down state. up(1): The controller is in up state. If coiCpriControllerAdminStatus is down(0) then coiCpriControllerOperStatus should be down(0). If coiCpriControllerAdminStatus is changed to up(1) then coiCpriControllerOperStatus should change to up(1), provided the controller is operational and ready to transmit traffic. It should remain in down(0) if there is a fault that prevents it from going to the up(1) state. ")


class _CoiCpriControllerLoopbackInfo_Type(Integer32):
    """Custom type coiCpriControllerLoopbackInfo based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("loopbackNone", 0),
          ("loopbackLine", 1),
          ("loopbackInternal", 2))
    )


_CoiCpriControllerLoopbackInfo_Type.__name__ = "Integer32"
_CoiCpriControllerLoopbackInfo_Object = MibTableColumn
coiCpriControllerLoopbackInfo = _CoiCpriControllerLoopbackInfo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 8),
    _CoiCpriControllerLoopbackInfo_Type()
)
coiCpriControllerLoopbackInfo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriControllerLoopbackInfo.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerLoopbackInfo.setDescription("This object gives the loopback value of the cpri controller, valid values are - loopbackNone(0): No controller loopback info loopbackLine(1): The controller loopback info is line level loopbackInternal(2): The controller loopback info is internal level. ")


class _CoiCpriControllerAlarmStatus_Type(Bits):
    """Custom type coiCpriControllerAlarmStatus based on Bits"""
    namedValues = NamedValues(
        *(("noAlarm", 0),
          ("los", 1),
          ("lof", 2),
          ("rai", 3),
          ("sdi", 4))
    )

_CoiCpriControllerAlarmStatus_Type.__name__ = "Bits"
_CoiCpriControllerAlarmStatus_Object = MibTableColumn
coiCpriControllerAlarmStatus = _CoiCpriControllerAlarmStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 9),
    _CoiCpriControllerAlarmStatus_Type()
)
coiCpriControllerAlarmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriControllerAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriControllerAlarmStatus.setDescription("This object indicates the current defect status of the cpri controller. Valid values are - noAlarm(0): No Alarm. This bit will be set when none of the following defect bits are set. los(1): LOS (Loss Of Signal). This bit will be set when LOS alarm condition is detected on the CPRI Rx side. lof(2): LOF (Loss Of Frame). This bit will be set when LOF alarm condition is detected on the CPRI Rx side. rai(3): RAI (Remote Alarm Indication). This bit will be set when RAI alarm condition reported in a control word. sdi(4): SDI (SAP Defect Indication). This bit will be set when SDI alarm condition reported in a control word.")
_CoiCpriRoeStats_ObjectIdentity = ObjectIdentity
coiCpriRoeStats = _CoiCpriRoeStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2)
)
_CoiCpriRoeStatsTable_ObjectIdentity = ObjectIdentity
coiCpriRoeStatsTable = _CoiCpriRoeStatsTable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1)
)
_CoiCpriRoeStatsEntry_Object = MibTableRow
coiCpriRoeStatsEntry = _CoiCpriRoeStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1)
)
coiCpriRoeStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    coiCpriRoeStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeStatsEntry.setDescription("An entry containing stas information on CPRI controller ROE port.")
_CoiCpriRoeRxFrames_Type = Counter64
_CoiCpriRoeRxFrames_Object = MibTableColumn
coiCpriRoeRxFrames = _CoiCpriRoeRxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 1),
    _CoiCpriRoeRxFrames_Type()
)
coiCpriRoeRxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeRxFrames.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeRxFrames.setDescription("This object gives the number of RoE frames received.")
_CoiCpriRoeDroppedFramesDetected_Type = Counter64
_CoiCpriRoeDroppedFramesDetected_Object = MibTableColumn
coiCpriRoeDroppedFramesDetected = _CoiCpriRoeDroppedFramesDetected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 2),
    _CoiCpriRoeDroppedFramesDetected_Type()
)
coiCpriRoeDroppedFramesDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeDroppedFramesDetected.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeDroppedFramesDetected.setDescription("This object gives the number of RoE frames dropped.")
_CoiCpriRoeStrayFramesDetected_Type = Counter64
_CoiCpriRoeStrayFramesDetected_Object = MibTableColumn
coiCpriRoeStrayFramesDetected = _CoiCpriRoeStrayFramesDetected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 3),
    _CoiCpriRoeStrayFramesDetected_Type()
)
coiCpriRoeStrayFramesDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeStrayFramesDetected.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeStrayFramesDetected.setDescription("This object gives the number of RoE stray frame detected.")
_CoiCpriRoeDuplicateFramesDetected_Type = Counter64
_CoiCpriRoeDuplicateFramesDetected_Object = MibTableColumn
coiCpriRoeDuplicateFramesDetected = _CoiCpriRoeDuplicateFramesDetected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 4),
    _CoiCpriRoeDuplicateFramesDetected_Type()
)
coiCpriRoeDuplicateFramesDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeDuplicateFramesDetected.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeDuplicateFramesDetected.setDescription("This object gives the number of RoE duplicate frame detected.")
_CoiCpriRoeOutOfSeqFramesDetected_Type = Counter64
_CoiCpriRoeOutOfSeqFramesDetected_Object = MibTableColumn
coiCpriRoeOutOfSeqFramesDetected = _CoiCpriRoeOutOfSeqFramesDetected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 5),
    _CoiCpriRoeOutOfSeqFramesDetected_Type()
)
coiCpriRoeOutOfSeqFramesDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeOutOfSeqFramesDetected.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeOutOfSeqFramesDetected.setDescription("This object gives the number of RoE out of sequence frame detected.")
_CoiCpriRoeOutOfSeqFramesDropped_Type = Counter64
_CoiCpriRoeOutOfSeqFramesDropped_Object = MibTableColumn
coiCpriRoeOutOfSeqFramesDropped = _CoiCpriRoeOutOfSeqFramesDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 6),
    _CoiCpriRoeOutOfSeqFramesDropped_Type()
)
coiCpriRoeOutOfSeqFramesDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeOutOfSeqFramesDropped.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeOutOfSeqFramesDropped.setDescription("This object gives the number of RoE out of sequence frames dropped.")
_CoiCpriRoeTxFrames_Type = Counter64
_CoiCpriRoeTxFrames_Object = MibTableColumn
coiCpriRoeTxFrames = _CoiCpriRoeTxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 7),
    _CoiCpriRoeTxFrames_Type()
)
coiCpriRoeTxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeTxFrames.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeTxFrames.setDescription("This object gives the number of RoE frames transmitted.")
_CoiCpriRoeIdleFramesSent_Type = Counter64
_CoiCpriRoeIdleFramesSent_Object = MibTableColumn
coiCpriRoeIdleFramesSent = _CoiCpriRoeIdleFramesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 8),
    _CoiCpriRoeIdleFramesSent_Type()
)
coiCpriRoeIdleFramesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeIdleFramesSent.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeIdleFramesSent.setDescription("This object gives the number of idle frames sent.")
_CoiCpriRoePktDelayVarMinVal_Type = Counter64
_CoiCpriRoePktDelayVarMinVal_Object = MibTableColumn
coiCpriRoePktDelayVarMinVal = _CoiCpriRoePktDelayVarMinVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 9),
    _CoiCpriRoePktDelayVarMinVal_Type()
)
coiCpriRoePktDelayVarMinVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoePktDelayVarMinVal.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoePktDelayVarMinVal.setDescription("This object gives the RoE packet-delay-variation min value.")
_CoiCpriRoePktDelayVarMaxVal_Type = Counter64
_CoiCpriRoePktDelayVarMaxVal_Object = MibTableColumn
coiCpriRoePktDelayVarMaxVal = _CoiCpriRoePktDelayVarMaxVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 10),
    _CoiCpriRoePktDelayVarMaxVal_Type()
)
coiCpriRoePktDelayVarMaxVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoePktDelayVarMaxVal.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoePktDelayVarMaxVal.setDescription("This object gives the RoE packet-delay-variation max value.")
_CoiCpriRoePktDelayVarAvgVal_Type = Counter64
_CoiCpriRoePktDelayVarAvgVal_Object = MibTableColumn
coiCpriRoePktDelayVarAvgVal = _CoiCpriRoePktDelayVarAvgVal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 11),
    _CoiCpriRoePktDelayVarAvgVal_Type()
)
coiCpriRoePktDelayVarAvgVal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoePktDelayVarAvgVal.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoePktDelayVarAvgVal.setDescription("This object gives the RoE packet-delay-variation avg value.")
_CoiCpriRoeLineCodeViolationDetected_Type = Counter64
_CoiCpriRoeLineCodeViolationDetected_Object = MibTableColumn
coiCpriRoeLineCodeViolationDetected = _CoiCpriRoeLineCodeViolationDetected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 12),
    _CoiCpriRoeLineCodeViolationDetected_Type()
)
coiCpriRoeLineCodeViolationDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeLineCodeViolationDetected.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeLineCodeViolationDetected.setDescription("This object gives the number of line-code-violation-detected on CPRI link.")
_CoiCpriRoeLineCodeViolationPropagated_Type = Counter64
_CoiCpriRoeLineCodeViolationPropagated_Object = MibTableColumn
coiCpriRoeLineCodeViolationPropagated = _CoiCpriRoeLineCodeViolationPropagated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 13),
    _CoiCpriRoeLineCodeViolationPropagated_Type()
)
coiCpriRoeLineCodeViolationPropagated.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeLineCodeViolationPropagated.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeLineCodeViolationPropagated.setDescription("This object gives the number of line-code-violation-propagated on CPRI link.")
_CoiCpriRoeErroredLengthFrames_Type = Counter64
_CoiCpriRoeErroredLengthFrames_Object = MibTableColumn
coiCpriRoeErroredLengthFrames = _CoiCpriRoeErroredLengthFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 2, 1, 1, 14),
    _CoiCpriRoeErroredLengthFrames_Type()
)
coiCpriRoeErroredLengthFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    coiCpriRoeErroredLengthFrames.setStatus("current")
if mibBuilder.loadTexts:
    coiCpriRoeErroredLengthFrames.setDescription("This object gives the number of RoE errored-length-frames value.")
_CiscoCpriMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCpriMIBConformance = _CiscoCpriMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2)
)
_CiscoCpriMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCpriMIBCompliances = _CiscoCpriMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 1)
)
_CiscoCpriMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCpriMIBGroups = _CiscoCpriMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CPRI-MIB",
    **{"ciscoCpriMIB": ciscoCpriMIB,
       "ciscoCpriMIBNotifs": ciscoCpriMIBNotifs,
       "ciscoCpriMIBObjects": ciscoCpriMIBObjects,
       "coiCpriController": coiCpriController,
       "coiCpriControllerTable": coiCpriControllerTable,
       "coiCpriControllerEntry": coiCpriControllerEntry,
       "coiCpriControllerSupportedRateList": coiCpriControllerSupportedRateList,
       "coiCpriControllerConfiguredRateList": coiCpriControllerConfiguredRateList,
       "coiCpriControllerNegotiatedRate": coiCpriControllerNegotiatedRate,
       "coiCpriControllerPortRole": coiCpriControllerPortRole,
       "coiCpriControllerL1StartupTimer": coiCpriControllerL1StartupTimer,
       "coiCpriControllerAdminStatus": coiCpriControllerAdminStatus,
       "coiCpriControllerOperStatus": coiCpriControllerOperStatus,
       "coiCpriControllerLoopbackInfo": coiCpriControllerLoopbackInfo,
       "coiCpriControllerAlarmStatus": coiCpriControllerAlarmStatus,
       "coiCpriRoeStats": coiCpriRoeStats,
       "coiCpriRoeStatsTable": coiCpriRoeStatsTable,
       "coiCpriRoeStatsEntry": coiCpriRoeStatsEntry,
       "coiCpriRoeRxFrames": coiCpriRoeRxFrames,
       "coiCpriRoeDroppedFramesDetected": coiCpriRoeDroppedFramesDetected,
       "coiCpriRoeStrayFramesDetected": coiCpriRoeStrayFramesDetected,
       "coiCpriRoeDuplicateFramesDetected": coiCpriRoeDuplicateFramesDetected,
       "coiCpriRoeOutOfSeqFramesDetected": coiCpriRoeOutOfSeqFramesDetected,
       "coiCpriRoeOutOfSeqFramesDropped": coiCpriRoeOutOfSeqFramesDropped,
       "coiCpriRoeTxFrames": coiCpriRoeTxFrames,
       "coiCpriRoeIdleFramesSent": coiCpriRoeIdleFramesSent,
       "coiCpriRoePktDelayVarMinVal": coiCpriRoePktDelayVarMinVal,
       "coiCpriRoePktDelayVarMaxVal": coiCpriRoePktDelayVarMaxVal,
       "coiCpriRoePktDelayVarAvgVal": coiCpriRoePktDelayVarAvgVal,
       "coiCpriRoeLineCodeViolationDetected": coiCpriRoeLineCodeViolationDetected,
       "coiCpriRoeLineCodeViolationPropagated": coiCpriRoeLineCodeViolationPropagated,
       "coiCpriRoeErroredLengthFrames": coiCpriRoeErroredLengthFrames,
       "ciscoCpriMIBConformance": ciscoCpriMIBConformance,
       "ciscoCpriMIBCompliances": ciscoCpriMIBCompliances,
       "ciscoCpriMIBGroups": ciscoCpriMIBGroups}
)
