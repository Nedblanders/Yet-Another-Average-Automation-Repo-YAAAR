# SNMP MIB module (CISCO-WIRELESS-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WIRELESS-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:22:00 2026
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
 CwrCwConsecutiveSevErrSecond,
 CwrCwDegradedMinute,
 CwrCwDegradedSecond,
 CwrCwErrorFreeSecond,
 CwrCwErroredSecond,
 CwrCwSeverelyErroredSecond,
 CwrOscState,
 CwrRFZeroIndex,
 CwrRadioSignalAttribute,
 CwrThreshLimitType,
 WirelessGauge64) = mibBuilder.importSymbols(
    "CISCO-WIRELESS-TC-MIB",
    "CwrCollectionAction",
    "CwrCollectionStatus",
    "CwrCwConsecutiveSevErrSecond",
    "CwrCwDegradedMinute",
    "CwrCwDegradedSecond",
    "CwrCwErrorFreeSecond",
    "CwrCwErroredSecond",
    "CwrCwSeverelyErroredSecond",
    "CwrOscState",
    "CwrRFZeroIndex",
    "CwrRadioSignalAttribute",
    "CwrThreshLimitType",
    "WirelessGauge64")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(OwnerString,) = mibBuilder.importSymbols(
    "RMON-MIB",
    "OwnerString")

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
 RowStatus,
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoWirelessIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136)
)
if mibBuilder.loadTexts:
    ciscoWirelessIfMIB.setRevisions(
        ("2006-01-04 10:03",
         "2000-02-21 15:00")
    )
if mibBuilder.loadTexts:
    ciscoWirelessIfMIB.setLastUpdated("200601041003Z")
if mibBuilder.loadTexts:
    ciscoWirelessIfMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoWirelessIfMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: wireless-nms@cisco.com")
if mibBuilder.loadTexts:
    ciscoWirelessIfMIB.setDescription("This is the MIB Module for the Cisco Wireless Radio Point to Point interface specification. I) Relationship of the Cisco Wireless Radio IF MIB to Interfaces MIB: One instance of the ifEntry exists for each wireless interface. The ifType of each such interface will be propWirelessP2P(157). If (at least) one IP address is active on an interface with this ifType without the use of any intervening (multiplexing) sub-layer, then it will appear in exactly two ifStackTable entries: i.e., for an ifType=propWirelessP2P(157) interface with ifIndex 'x', the ifStackTable will contain: ifStackStatus.0.x=active ifStackStatus.x.0=active The ifTestTable and ifRcvAddressTable are not supported by this ifType. II) ifEntry for the Wireless MAC Layer: The ifEntry for the wireless MAC Layer supports the following groups in the Interfaces MIB : a. ifGeneralInformationGroup b. ifHCPacketGroup For all those objects where the behavior is as defined in the Interfaces MIB, refer to Interfaces MIB for description. Special conditions or exceptions are explicitly documented here. IfTable Attribute Comments ================= =============================================== ifType, The IANA value of propWirelessP2P(157). ifMtu, Return 1500. ifSpeed, Current configured bandwidth. It can be 1.5Mbits/sec to 12Mbits/sec. ifPhysAddress, Return 0 length octet string. ifAdminStatus, The administrative status of this interface. ifOperStatus, The current operational status of the wireless MAC layer interface. ifLastChange, Refer to the Interfaces MIB. ifInMulticastPkts, Returns 0. ifInBroadcastPkts, Returns 0. ifOutMulticastPkts, Returns 0. ifOutBroadcastPkts, Returns 0. ifHCInMulticastPkts, Not supported. ifHCInBroadcastPkts, Not supported. ifHCOutMulticastPkts, Not supported. ifHCOutBroadcastPkts, Not supported. Glossary The following terms are used in the MIB definitions below. Radio Interface: The interface that provides the wireless communication features. Radio Link: The bi-directional wireless link that exists between two communicating radio. Radio PHY: Represents the transmission characteristics of the Radio Link. RF Unit: The Radio Frequency components and the associated antennas. ARQ: Automatic Repeat Query. Cisco Wireless MIB Organization The Cisco Wireless Radio IF MIB provides the following management groups : o. Radio Base Group This group contains common information about a radio interface . It provides facilities to configure attributes such as self-test, acquisition mode, etc. It includes configuration information used to set up a radio link. o. Radio PHY Quality Group This group provides facilities to control/tune the transmission and reception quality of the Radio Link. The quality of the Radio Link is measured using the metrics defined in radio Radio Link metrics group. o. Radio Frequency Resource Group This contains information about the Radio frequency transmission and reception resources available on the system. This group determines the portions of the radio spectrum at which the radio subsystem can operate. This group in conjunction with the radio PHY group determine the acutal spectrum that gets used for communications. o. Radio Link Metrics Group This group contains metrics to measure the quality of radio Link. This includes metrics such as total received codeword errors, resync count, errored seconds etc. o. Radio Signal Group This group contains information about the radio signal(s) that were received or attributes of the radio signals computed from received signals. This group models the real-time data that is collected. The key characteristics are: 1. The amount of information captured in these parameters is large and cannot be modeled as single values. 2. They represent real-time information, which cannot be polled for as well. 3. Hardware captures this information. All the radio signal characteristics are modeled in three ways: 1. Histogram 2. Timelines 3. Snapshots For management purposes radio signal characteristics are made accessible via: 1. History Group 2. Timeline Group 3. Snapshot Group These groups are described below. o. History Group This group contains information about the radio system characteristics which are inherently modeled as historgrams. Certain characteristics of the radio system may be captured as histograms by the hardware. The user may configure these histograms as needed. It exists for the following reasons: 1. The amount of information contained in these parameters is large and cannot be modeled as single values. 2. They represent real-time information, which cannot be polled for as well. 3. Key signal processing information cannot be captured by normal SNMP (say 1 sec poll interval) monitoring. 4. Hardware captures this information as histograms. 5. In wireless environments this is key information that can be captured for fault and performance management. o. Timeline Group This group contains information about how raw radio signal characteristics that may be captured. Timelines are normally associated with a threshold defined in the threshold group. o. Threshold Group This provides provides facilities to define thresholds on the raw signal attributes that are processed by the hardware. Normally thresholds are used in conjunction with Timelines to capture specific radio signal behavior. o. Snapshot Group This group provides facilities that may be used to capture multiple radio signal attributes keyed to a single user initiated trigger. Simultaneous capture of multiple real-time attributes keyed to a single trigger provides indepth information about the behavior of the system. o. Test Group This provides facilities to establish loopback at various points in the hardware for diagnostic purposes. o. Antenna Group This group provides information about the antenna resources installed and available for use. o. Trap Group It provides the list of traps that the wireless system will generate.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CwrRadioMibObjects_ObjectIdentity = ObjectIdentity
cwrRadioMibObjects = _CwrRadioMibObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1)
)
_CwrRadioInternal_ObjectIdentity = ObjectIdentity
cwrRadioInternal = _CwrRadioInternal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1)
)
_CwrTestGroup_ObjectIdentity = ObjectIdentity
cwrTestGroup = _CwrTestGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1, 1)
)
_CwrLoopbackTable_Object = MibTable
cwrLoopbackTable = _CwrLoopbackTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cwrLoopbackTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrLoopbackTable.setDescription("This table provides facilities to establish loopback points in the radio hardware to exercise various sections of the hardware.")
_CwrLoopbackEntry_Object = MibTableRow
cwrLoopbackEntry = _CwrLoopbackEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1, 1, 1, 1)
)
cwrLoopbackEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrLoopbackEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrLoopbackEntry.setDescription("There exists one such entry for every interface in the ifTable which has an ifType of propWirelessP2P(157).")


class _CwrLocalLoopbackPoint_Type(Integer32):
    """Custom type cwrLocalLoopbackPoint based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("codec", 1),
          ("framer", 2),
          ("fir", 3),
          ("if", 4),
          ("rf", 5),
          ("rfDiversity", 6),
          ("ifMain", 7),
          ("ifDiversity", 8))
    )


_CwrLocalLoopbackPoint_Type.__name__ = "Integer32"
_CwrLocalLoopbackPoint_Object = MibTableColumn
cwrLocalLoopbackPoint = _CwrLocalLoopbackPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1, 1, 1, 1, 1),
    _CwrLocalLoopbackPoint_Type()
)
cwrLocalLoopbackPoint.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLocalLoopbackPoint.setStatus("current")
if mibBuilder.loadTexts:
    cwrLocalLoopbackPoint.setDescription("This object represents the point in the system where the data signal is looped back. none(0) - no loopback codec(1) - loopback at the Encoder/Decoder module. This exercises the framer, and codec modules framer(2) - loopback at the 'framer' module. fir(3) - loopback at the 'Finite Impulse Response' module. This exercises the framer, codec, and FIR modules. if(4) - loopback at the 'Internal Frequency' module using both the main and the diversity receive paths. This exercises the framer, codec, FIR, and IF modules. rf(5) - loopback at the main RF unit via the main receive path in the IF module. This exercises the framer, codec, FIR, IF, and RF modules. rfDiversity(6) - loopback at the main RF unit but route it through the diversity receive path in the IF module. This exercises the framer, codec, FIR, IF, and RF modules. ifMain(7) - loopack at the IF module using only the Main receive path. This exercises the framer, codec, FIR, and IF modules. ifDiversity(8) - loopack at the IF module using only the diversity receive path. This exercises the framer, codec, FIR, and IF modules.")
_CwrScopePortTable_Object = MibTable
cwrScopePortTable = _CwrScopePortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cwrScopePortTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrScopePortTable.setDescription("This table provides facilities to redirect a portion of the signal being processed by a DSP to a scope port on the radio. An oscilloscope may be connected to the scope port to analyze the signal.")
_CwrScopePortEntry_Object = MibTableRow
cwrScopePortEntry = _CwrScopePortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1, 1, 2, 1)
)
cwrScopePortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrScopePortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrScopePortEntry.setDescription("There exists one such entry for every interface in the ifTable which has an ifType of propWirelessP2P(157).")
_CwrScopePortOn_Type = TruthValue
_CwrScopePortOn_Object = MibTableColumn
cwrScopePortOn = _CwrScopePortOn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1, 1, 2, 1, 1),
    _CwrScopePortOn_Type()
)
cwrScopePortOn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrScopePortOn.setStatus("current")
if mibBuilder.loadTexts:
    cwrScopePortOn.setDescription("If set to true(1), then the DSP identified by cwrScopePortDsp, will redirect a portion of the output signal for the attribute identified by cwrScopeAttribute to the scope port.")


class _CwrScopePortDsp_Type(Integer32):
    """Custom type cwrScopePortDsp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_CwrScopePortDsp_Type.__name__ = "Integer32"
_CwrScopePortDsp_Object = MibTableColumn
cwrScopePortDsp = _CwrScopePortDsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1, 1, 2, 1, 2),
    _CwrScopePortDsp_Type()
)
cwrScopePortDsp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrScopePortDsp.setStatus("current")
if mibBuilder.loadTexts:
    cwrScopePortDsp.setDescription("This identifies the DSP that should redirect a portion of the signal data to the scope port.")


class _CwrScopePortAttribute_Type(Integer32):
    """Custom type cwrScopePortAttribute based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrScopePortAttribute_Type.__name__ = "Integer32"
_CwrScopePortAttribute_Object = MibTableColumn
cwrScopePortAttribute = _CwrScopePortAttribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 1, 1, 2, 1, 3),
    _CwrScopePortAttribute_Type()
)
cwrScopePortAttribute.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrScopePortAttribute.setStatus("current")
if mibBuilder.loadTexts:
    cwrScopePortAttribute.setDescription("This represents the attribute to be redirected to the scope port. The attributes that may be redirected to scope port is the same as that identified in cwrSnapshotType.")
_CwrRadioCommon_ObjectIdentity = ObjectIdentity
cwrRadioCommon = _CwrRadioCommon_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 2)
)


class _CwrRadioNextIndex_Type(Integer32):
    """Custom type cwrRadioNextIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrRadioNextIndex_Type.__name__ = "Integer32"
_CwrRadioNextIndex_Object = MibScalar
cwrRadioNextIndex = _CwrRadioNextIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 2, 1),
    _CwrRadioNextIndex_Type()
)
cwrRadioNextIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRadioNextIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrRadioNextIndex.setDescription("This object should be used to generate unique indices when creating rows in the cwrRadioHistoryGroup, cwrRadioTimelineGroup, and the cwrRadioSnapshotGroup. Every GET request will generate a new index. The index will not be unique across power cycles of the router.")
_CwrRadioBaseGroup_ObjectIdentity = ObjectIdentity
cwrRadioBaseGroup = _CwrRadioBaseGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3)
)
_CwrRadioBaseTable_Object = MibTable
cwrRadioBaseTable = _CwrRadioBaseTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cwrRadioBaseTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrRadioBaseTable.setDescription("This table contains information about the radio common to both the transmit and receive sides.")
_CwrRadioBaseEntry_Object = MibTableRow
cwrRadioBaseEntry = _CwrRadioBaseEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1, 1)
)
cwrRadioBaseEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrRadioBaseEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrRadioBaseEntry.setDescription("There exists one such entry for every interface in the ifTable which has an ifType of propWirelessP2P(157). Each of these entries are indexed by the value of ifIndex as defined in RFC2863.")


class _CwrAcquisitionMode_Type(Integer32):
    """Custom type cwrAcquisitionMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("master", 1),
          ("slave", 2))
    )


_CwrAcquisitionMode_Type.__name__ = "Integer32"
_CwrAcquisitionMode_Object = MibTableColumn
cwrAcquisitionMode = _CwrAcquisitionMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1, 1, 2),
    _CwrAcquisitionMode_Type()
)
cwrAcquisitionMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrAcquisitionMode.setStatus("current")
if mibBuilder.loadTexts:
    cwrAcquisitionMode.setDescription("This object specifies whether the radio should act as the master or as the slave. The slave radio tracks the master's frequency.")


class _CwrSelfTest_Type(Integer32):
    """Custom type cwrSelfTest based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("off", 1),
          ("once", 2),
          ("always", 3))
    )


_CwrSelfTest_Type.__name__ = "Integer32"
_CwrSelfTest_Object = MibTableColumn
cwrSelfTest = _CwrSelfTest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1, 1, 3),
    _CwrSelfTest_Type()
)
cwrSelfTest.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrSelfTest.setStatus("current")
if mibBuilder.loadTexts:
    cwrSelfTest.setDescription("This object specifies the whether self test should be executed and if so whether to do it every time the radio link is started. Any changes made to this object will reflected the next time the radio link is started. off(1) - Self test never performed. once(2) - Self test will be performed the next time the radio link is started. always(3) - Every time the radio link is started.")
_CwrBasePrivacySupport_Type = TruthValue
_CwrBasePrivacySupport_Object = MibTableColumn
cwrBasePrivacySupport = _CwrBasePrivacySupport_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1, 1, 4),
    _CwrBasePrivacySupport_Type()
)
cwrBasePrivacySupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBasePrivacySupport.setStatus("current")
if mibBuilder.loadTexts:
    cwrBasePrivacySupport.setDescription("This object specifies whether the Baseline Privacy feature is available for use on this radio interface. If true then privacy is supported.")
_CwrTxRfIndex_Type = CwrRFZeroIndex
_CwrTxRfIndex_Object = MibTableColumn
cwrTxRfIndex = _CwrTxRfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1, 1, 5),
    _CwrTxRfIndex_Type()
)
cwrTxRfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrTxRfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrTxRfIndex.setDescription("This object specifies the index into the cwrRfTable identifying the antenna used for transmission. This index will be 0 if the associated transmit antenna is not present.")
_CwrRx1RfIndex_Type = CwrRFZeroIndex
_CwrRx1RfIndex_Object = MibTableColumn
cwrRx1RfIndex = _CwrRx1RfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1, 1, 6),
    _CwrRx1RfIndex_Type()
)
cwrRx1RfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRx1RfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrRx1RfIndex.setDescription("This object specifies the index of the first receive antenna identified by the cwrRfTable. This index will be 0 if the associated receive antenna is not present.")
_CwrRx2RfIndex_Type = CwrRFZeroIndex
_CwrRx2RfIndex_Object = MibTableColumn
cwrRx2RfIndex = _CwrRx2RfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1, 1, 7),
    _CwrRx2RfIndex_Type()
)
cwrRx2RfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRx2RfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrRx2RfIndex.setDescription("This object specifies the index of the second receive antenna in the cwrRfTable. This index will be 0 if the associated receive antenna is not present.")
_CwrClockRefExt_Type = TruthValue
_CwrClockRefExt_Object = MibTableColumn
cwrClockRefExt = _CwrClockRefExt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1, 1, 8),
    _CwrClockRefExt_Type()
)
cwrClockRefExt.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrClockRefExt.setStatus("current")
if mibBuilder.loadTexts:
    cwrClockRefExt.setDescription("When this object is set to true(1), the wireless radio uses a 10MHz external reference clock.")
_CwrAntAlignment_Type = TruthValue
_CwrAntAlignment_Object = MibTableColumn
cwrAntAlignment = _CwrAntAlignment_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 1, 1, 9),
    _CwrAntAlignment_Type()
)
cwrAntAlignment.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrAntAlignment.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntAlignment.setDescription("For normal operation this should be set to false(2). If it set true(1), then the radio link is placed in antenna alignment mode. In this mode control signals are sent to the RF resource which enables the operator to monitor the signal received strength at the RF resource. This is mainly used for antenna steering i.e. positioning the antenna for the best possible signal reception. If set to true(1), the radio link's response to rapid changes in signal strength may potentially be affected.")
_CwrRadioPhyTable_Object = MibTable
cwrRadioPhyTable = _CwrRadioPhyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cwrRadioPhyTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrRadioPhyTable.setDescription("This table contains information about the currently configured physical layer. These configuration paramters must match the corresponding configuration parameter at the remote end for the wireless link to be established.")
_CwrRadioPhyEntry_Object = MibTableRow
cwrRadioPhyEntry = _CwrRadioPhyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1)
)
cwrRadioPhyEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrRadioPhyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrRadioPhyEntry.setDescription("There exists one such entry for every interface in the ifTable which has an ifType of propWirelessP2P(157). Each of these entries are indexed by the value of ifIndex as defined in RFC2863.")


class _CwrNumRxAntenna_Type(Integer32):
    """Custom type cwrNumRxAntenna based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2),
    )


_CwrNumRxAntenna_Type.__name__ = "Integer32"
_CwrNumRxAntenna_Object = MibTableColumn
cwrNumRxAntenna = _CwrNumRxAntenna_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 1),
    _CwrNumRxAntenna_Type()
)
cwrNumRxAntenna.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrNumRxAntenna.setStatus("current")
if mibBuilder.loadTexts:
    cwrNumRxAntenna.setDescription("This object specifies the number of antennas to be used to receive the wireless transmissions.")


class _CwrBandwidth_Type(Integer32):
    """Custom type cwrBandwidth based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500000000),
    )


_CwrBandwidth_Type.__name__ = "Integer32"
_CwrBandwidth_Object = MibTableColumn
cwrBandwidth = _CwrBandwidth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 2),
    _CwrBandwidth_Type()
)
cwrBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    cwrBandwidth.setUnits("Hz")
if mibBuilder.loadTexts:
    cwrBandwidth.setDescription("This object specifies the bandwidth to use. Given bandwidth, the actual throughput of the radio link is determined by the cwrThroughput setting.")


class _CwrThroughput_Type(Integer32):
    """Custom type cwrThroughput based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("high", 1),
          ("medium", 2),
          ("low", 3))
    )


_CwrThroughput_Type.__name__ = "Integer32"
_CwrThroughput_Object = MibTableColumn
cwrThroughput = _CwrThroughput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 3),
    _CwrThroughput_Type()
)
cwrThroughput.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrThroughput.setStatus("current")
if mibBuilder.loadTexts:
    cwrThroughput.setDescription("This represents an throughput expected of the identified radio link. There are 3 possible settings. The settings provide a tradeoff between bandwidth and the reliability of the radio link. The settings are: high(1): For a high throughput. The radio hardware will be configured such that it, favors throughput over error correction. It may not be able to correct all received errors. medium(2): This is a balance between high and low. low(3): The radio hardware is configured such that it trades off throughput for latency and error correction. It tries its very best to correct errors it detects.")


class _CwrOperatingBand_Type(Integer32):
    """Custom type cwrOperatingBand based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("bandUNII", 1),
          ("bandMMDS", 2),
          ("bandOther", 3))
    )


_CwrOperatingBand_Type.__name__ = "Integer32"
_CwrOperatingBand_Object = MibTableColumn
cwrOperatingBand = _CwrOperatingBand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 4),
    _CwrOperatingBand_Type()
)
cwrOperatingBand.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrOperatingBand.setStatus("current")
if mibBuilder.loadTexts:
    cwrOperatingBand.setDescription("This object represents the portion of the frequency spectrum in which the radio PHY will operate. bandUNII(1) - The U-NII (Unlicensed National Information Infrastructure) band represents the frequency range 5725.25 to 5823.75 MHz. bandMMDS(2) - The MMDS (Multichannel Multipoint Distribution Service) band represents the frequency range 2150.75 to 2688.25 MHz. bandOther(3)- For all other frequenciy ranges.")


class _CwrTxFrequency_Type(Integer32):
    """Custom type cwrTxFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 6000000),
    )


_CwrTxFrequency_Type.__name__ = "Integer32"
_CwrTxFrequency_Object = MibTableColumn
cwrTxFrequency = _CwrTxFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 5),
    _CwrTxFrequency_Type()
)
cwrTxFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrTxFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cwrTxFrequency.setUnits("10Khz")
if mibBuilder.loadTexts:
    cwrTxFrequency.setDescription("This object represents the center frequency that will be used to transmit data over the radio PHY. The specified transmit frequency must match the operating band and the capability of the RF resource connected to the radio.")


class _CwrRxFrequency_Type(Integer32):
    """Custom type cwrRxFrequency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 6000000),
    )


_CwrRxFrequency_Type.__name__ = "Integer32"
_CwrRxFrequency_Object = MibTableColumn
cwrRxFrequency = _CwrRxFrequency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 6),
    _CwrRxFrequency_Type()
)
cwrRxFrequency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrRxFrequency.setStatus("current")
if mibBuilder.loadTexts:
    cwrRxFrequency.setUnits("10Khz")
if mibBuilder.loadTexts:
    cwrRxFrequency.setDescription("This object represents the center frequency that will be used to receive transmissions over the radio PHY. The specified receive frequency must match the operating band and the capability of the RF resource connected to the radio. The transmit frequency at the local end must be identical to the receive frequency at the remote end for a wireless link to be established.")


class _CwrTxPower_Type(Integer32):
    """Custom type cwrTxPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-80, 50),
    )


_CwrTxPower_Type.__name__ = "Integer32"
_CwrTxPower_Object = MibTableColumn
cwrTxPower = _CwrTxPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 7),
    _CwrTxPower_Type()
)
cwrTxPower.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrTxPower.setStatus("current")
if mibBuilder.loadTexts:
    cwrTxPower.setUnits("dBm - decibel milliwatts")
if mibBuilder.loadTexts:
    cwrTxPower.setDescription("This object represents the power that the antenna will transmit. The minimum average transmit power for the U-NII or MMDS band is 0.01 microwatts (-80 dBm). Maximum average transmit power: For the MMDS band is 2 Watts i.e. (+33dBm). For the U-NII band is 100 milliwatts i.e. (+20dBm). The power is specified in dBm.")


class _CwrCableLoss_Type(Integer32):
    """Custom type cwrCableLoss based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 50),
    )


_CwrCableLoss_Type.__name__ = "Integer32"
_CwrCableLoss_Object = MibTableColumn
cwrCableLoss = _CwrCableLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 8),
    _CwrCableLoss_Type()
)
cwrCableLoss.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrCableLoss.setStatus("current")
if mibBuilder.loadTexts:
    cwrCableLoss.setUnits("dB - decibel")
if mibBuilder.loadTexts:
    cwrCableLoss.setDescription("This object represents the measured loss in signal power in dB that is imposed by the cable connecting the radio to the antenna head. This value enables the hardware to compensate for the cable loss by adjusting the gain appropriately. A value of 0 represents no degradation in signal due to the cable. This cable loss applies to the transmit antenna identified by cwrTxRfIndex.")


class _CwrOpStatus_Type(Integer32):
    """Custom type cwrOpStatus based on Integer32"""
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
        *(("notOperational", 1),
          ("selftest", 2),
          ("download", 3),
          ("txOnly", 4),
          ("acquiring", 5),
          ("receiveUp", 6),
          ("transmitUp", 7),
          ("linkOperational", 8))
    )


_CwrOpStatus_Type.__name__ = "Integer32"
_CwrOpStatus_Object = MibTableColumn
cwrOpStatus = _CwrOpStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 9),
    _CwrOpStatus_Type()
)
cwrOpStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrOpStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrOpStatus.setDescription("This represents the current state of a radio Link. notOperational(1): The link is not operational. selftest(2) : Power on self test in progress download(3): Image download is in progress. txOnly(4): The radio link will switch to this state if the radio link is configured for transmit only. acquiring(5): Attempting to sync up with the far end transmitter. receiveUp(6): The receive side of the radio link has successfully sync'ed up with remote end. transmitUp(7): Transmit side of the radio link is up and running. linkOperational(8): The radio link is ready for duplex communication.")


class _CwrCableLossDiversity_Type(Integer32):
    """Custom type cwrCableLossDiversity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 50),
    )


_CwrCableLossDiversity_Type.__name__ = "Integer32"
_CwrCableLossDiversity_Object = MibTableColumn
cwrCableLossDiversity = _CwrCableLossDiversity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 10),
    _CwrCableLossDiversity_Type()
)
cwrCableLossDiversity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrCableLossDiversity.setStatus("current")
if mibBuilder.loadTexts:
    cwrCableLossDiversity.setUnits("dB - decibel")
if mibBuilder.loadTexts:
    cwrCableLossDiversity.setDescription("This object represents the measured loss in signal power in dB that is imposed by the cable connecting the radio to the antenna head. This value enables the hardware to compensate for the cable loss by adjusting the gain appropriately. A value of 0 represents no degradation in signal due to the cable. This cable loss applies to the receive antenna identified by cwrRxRf2Index.")


class _CwrBurstSize_Type(Integer32):
    """Custom type cwrBurstSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("small", 1),
          ("medium", 2),
          ("large", 3))
    )


_CwrBurstSize_Type.__name__ = "Integer32"
_CwrBurstSize_Object = MibTableColumn
cwrBurstSize = _CwrBurstSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 3, 2, 1, 11),
    _CwrBurstSize_Type()
)
cwrBurstSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    cwrBurstSize.setDescription("This object defines the time duration of the data burst sent over the air. The burst size is dependant on the capability of the ODU which is represented by the cwrBurstSizeGroup variable in the cwrRfTable. The user must set this object based on the value of cwrBurstSizeGroup in the cwrRfTable. The approximate time duration for each of the burst sizes are: small(1): 50 microseconds medium(2): 100 microseconds large(3): 200 microseconds")
_CwrRadioPhyQualityGroup_ObjectIdentity = ObjectIdentity
cwrRadioPhyQualityGroup = _CwrRadioPhyQualityGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4)
)
_CwrPhyQualityTable_Object = MibTable
cwrPhyQualityTable = _CwrPhyQualityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cwrPhyQualityTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrPhyQualityTable.setDescription("This table contains information about the radio PHY quality control parameters. Note that the parameters in this table are automatically determined by the parameters configured in the cwrRadioPhyTable. These parameters may further be used to tune the characteristics when needed.")
_CwrPhyQualityEntry_Object = MibTableRow
cwrPhyQualityEntry = _CwrPhyQualityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1)
)
cwrPhyQualityEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrPhyQualityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrPhyQualityEntry.setDescription("There exists one such entry for every interface in the ifTable which has an ifType of propWirelessP2P(157). Each of these entries are indexed by the value of ifIndex as defined in RFC2863.")


class _CwrArqPctBw_Type(Integer32):
    """Custom type cwrArqPctBw based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CwrArqPctBw_Type.__name__ = "Integer32"
_CwrArqPctBw_Object = MibTableColumn
cwrArqPctBw = _CwrArqPctBw_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1, 1),
    _CwrArqPctBw_Type()
)
cwrArqPctBw.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrArqPctBw.setStatus("current")
if mibBuilder.loadTexts:
    cwrArqPctBw.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    cwrArqPctBw.setDescription("This object specifies the percentage of the total radio PHY bandwidth available to the ARQ engine. Some or all of this allocated bandwidth is used to when detected errors are corrected. The percentage will be approximated to the closest value supported by the ARQ engine.")


class _CwrArqVoiceLatency_Type(Integer32):
    """Custom type cwrArqVoiceLatency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrArqVoiceLatency_Type.__name__ = "Integer32"
_CwrArqVoiceLatency_Object = MibTableColumn
cwrArqVoiceLatency = _CwrArqVoiceLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1, 2),
    _CwrArqVoiceLatency_Type()
)
cwrArqVoiceLatency.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArqVoiceLatency.setStatus("current")
if mibBuilder.loadTexts:
    cwrArqVoiceLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cwrArqVoiceLatency.setDescription("This object identifies the latency value for voice data.")


class _CwrArqDataLatency_Type(Integer32):
    """Custom type cwrArqDataLatency based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrArqDataLatency_Type.__name__ = "Integer32"
_CwrArqDataLatency_Object = MibTableColumn
cwrArqDataLatency = _CwrArqDataLatency_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1, 3),
    _CwrArqDataLatency_Type()
)
cwrArqDataLatency.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrArqDataLatency.setStatus("current")
if mibBuilder.loadTexts:
    cwrArqDataLatency.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cwrArqDataLatency.setDescription("This object specifies the expected latency values for data. Reducing the latency, provides the ARQ engine less time to correct codeword errors. So if latency is reduced sufficiently, the data throughput will get effected. Also note that the latency values on both ends of the link should be kept identical, else the data throughput will be effected.")


class _CwrArqBurstSize_Type(Integer32):
    """Custom type cwrArqBurstSize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 63),
    )


_CwrArqBurstSize_Type.__name__ = "Integer32"
_CwrArqBurstSize_Object = MibTableColumn
cwrArqBurstSize = _CwrArqBurstSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1, 4),
    _CwrArqBurstSize_Type()
)
cwrArqBurstSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrArqBurstSize.setStatus("current")
if mibBuilder.loadTexts:
    cwrArqBurstSize.setDescription("This object specifies the maximum number of consecutive ARQ codewords that will be transmitted. ARQ codewords are transmitted for error correction. When an ARQ codeword is transmitted, a data codeword cannot be transmitted in that time slot, resulting jitter on the received data stream. Lower the value of the burst size, lower the peak jitter values.")


class _CwrArqTypicalBitRate_Type(Integer32):
    """Custom type cwrArqTypicalBitRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 45000000),
    )


_CwrArqTypicalBitRate_Type.__name__ = "Integer32"
_CwrArqTypicalBitRate_Object = MibTableColumn
cwrArqTypicalBitRate = _CwrArqTypicalBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1, 5),
    _CwrArqTypicalBitRate_Type()
)
cwrArqTypicalBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArqTypicalBitRate.setStatus("current")
if mibBuilder.loadTexts:
    cwrArqTypicalBitRate.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cwrArqTypicalBitRate.setDescription("This object specifies the typical error free bit rate that is possible on this link given the current configuration as specified in the cwrRadioPhyTable. If the radio channel is excessively noisy then the bit rate will be lower than this value")


class _CwrArqMinBitRate_Type(Integer32):
    """Custom type cwrArqMinBitRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 45000000),
    )


_CwrArqMinBitRate_Type.__name__ = "Integer32"
_CwrArqMinBitRate_Object = MibTableColumn
cwrArqMinBitRate = _CwrArqMinBitRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1, 6),
    _CwrArqMinBitRate_Type()
)
cwrArqMinBitRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArqMinBitRate.setStatus("current")
if mibBuilder.loadTexts:
    cwrArqMinBitRate.setUnits("bits/sec")
if mibBuilder.loadTexts:
    cwrArqMinBitRate.setDescription("This object specifies the minimum error free bit rate that is supported on this link given the current configuration as specified in the cwrRadioPhyTable and the settings in this table.")


class _CwrArqMaxLatencyJitter_Type(Integer32):
    """Custom type cwrArqMaxLatencyJitter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 22000),
    )


_CwrArqMaxLatencyJitter_Type.__name__ = "Integer32"
_CwrArqMaxLatencyJitter_Object = MibTableColumn
cwrArqMaxLatencyJitter = _CwrArqMaxLatencyJitter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1, 7),
    _CwrArqMaxLatencyJitter_Type()
)
cwrArqMaxLatencyJitter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArqMaxLatencyJitter.setStatus("current")
if mibBuilder.loadTexts:
    cwrArqMaxLatencyJitter.setUnits("microseconds")
if mibBuilder.loadTexts:
    cwrArqMaxLatencyJitter.setDescription("This object specifies the maximum latency jitter introduced by the ARQ engine, based on the settings defined in this table.")
_CwrArqReset_Type = TruthValue
_CwrArqReset_Object = MibTableColumn
cwrArqReset = _CwrArqReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1, 8),
    _CwrArqReset_Type()
)
cwrArqReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrArqReset.setStatus("current")
if mibBuilder.loadTexts:
    cwrArqReset.setDescription("This object when set to true will force the PHY quality parameters to be reset from the cwrRadioPhyTable. Reading this object will always return false. This is useful when arbitrary changes to the ARQ parameters have to be reset to known consistent valid values.")
_CwrArqOn_Type = TruthValue
_CwrArqOn_Object = MibTableColumn
cwrArqOn = _CwrArqOn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 1, 1, 9),
    _CwrArqOn_Type()
)
cwrArqOn.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrArqOn.setStatus("current")
if mibBuilder.loadTexts:
    cwrArqOn.setDescription("This object when set to true will enable the Automatic Repeat Query subsystem. Disabling the ARQ subsystem disables a major error correction mechanism of the radio, due to which an operating radio PHY may suffer large performance degradation.")
_CwrPhyCorrectedBytesTable_Object = MibTable
cwrPhyCorrectedBytesTable = _CwrPhyCorrectedBytesTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cwrPhyCorrectedBytesTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrPhyCorrectedBytesTable.setDescription("This provides information on the number of byte detected and corrected by the ARQ engine. The ARQ engine can correct up to 9 consecutive byte errors. This table keeps a count of the number of byte errors corrected over time. The values in this table are cumulated from link power up.")
_CwrPhyCorrectedBytesEntry_Object = MibTableRow
cwrPhyCorrectedBytesEntry = _CwrPhyCorrectedBytesEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1)
)
cwrPhyCorrectedBytesEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrPhyCorrectedBytesEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrPhyCorrectedBytesEntry.setDescription("There exists one such entry for every interface in the ifTable which has an ifType of propWirelessP2P(157). Each of these entries are indexed by the value of ifIndex as defined in RFC2863.")
_CwrArq1ByteErrs_Type = Counter64
_CwrArq1ByteErrs_Object = MibTableColumn
cwrArq1ByteErrs = _CwrArq1ByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1, 1),
    _CwrArq1ByteErrs_Type()
)
cwrArq1ByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArq1ByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwrArq1ByteErrs.setDescription("This object identifies the number of 1 byte errors that were corrected since the the radio link reached linkOperational state.")
_CwrArq2ByteErrs_Type = Counter64
_CwrArq2ByteErrs_Object = MibTableColumn
cwrArq2ByteErrs = _CwrArq2ByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1, 2),
    _CwrArq2ByteErrs_Type()
)
cwrArq2ByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArq2ByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwrArq2ByteErrs.setDescription("This object identifies the number of consecutive 2 byte errors that were corrected since the the radio link reached linkOperational state.")
_CwrArq3ByteErrs_Type = Counter64
_CwrArq3ByteErrs_Object = MibTableColumn
cwrArq3ByteErrs = _CwrArq3ByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1, 3),
    _CwrArq3ByteErrs_Type()
)
cwrArq3ByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArq3ByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwrArq3ByteErrs.setDescription("This object identifies the number of consecutive 3 byte errors that were corrected since the the radio link reached linkOperational state.")
_CwrArq4ByteErrs_Type = Counter64
_CwrArq4ByteErrs_Object = MibTableColumn
cwrArq4ByteErrs = _CwrArq4ByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1, 4),
    _CwrArq4ByteErrs_Type()
)
cwrArq4ByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArq4ByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwrArq4ByteErrs.setDescription("This object identifies the number of consecutive 4 byte errors that were corrected since the the radio link reached linkOperational state.")
_CwrArq5ByteErrs_Type = Counter64
_CwrArq5ByteErrs_Object = MibTableColumn
cwrArq5ByteErrs = _CwrArq5ByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1, 5),
    _CwrArq5ByteErrs_Type()
)
cwrArq5ByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArq5ByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwrArq5ByteErrs.setDescription("This object identifies the number of consecutive 5 byte errors that were corrected since the the radio link reached linkOperational state.")
_CwrArq6ByteErrs_Type = Counter64
_CwrArq6ByteErrs_Object = MibTableColumn
cwrArq6ByteErrs = _CwrArq6ByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1, 6),
    _CwrArq6ByteErrs_Type()
)
cwrArq6ByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArq6ByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwrArq6ByteErrs.setDescription("This object identifies the number of consecutive 6 byte errors that were corrected since the the radio link reached linkOperational state.")
_CwrArq7ByteErrs_Type = Counter64
_CwrArq7ByteErrs_Object = MibTableColumn
cwrArq7ByteErrs = _CwrArq7ByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1, 7),
    _CwrArq7ByteErrs_Type()
)
cwrArq7ByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArq7ByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwrArq7ByteErrs.setDescription("This object identifies the number of consecutive 7 byte errors that were corrected since the the radio link reached linkOperational state.")
_CwrArq8ByteErrs_Type = Counter64
_CwrArq8ByteErrs_Object = MibTableColumn
cwrArq8ByteErrs = _CwrArq8ByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1, 8),
    _CwrArq8ByteErrs_Type()
)
cwrArq8ByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArq8ByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwrArq8ByteErrs.setDescription("This object identifies the number of consecutive 8 byte errors that were corrected since the the radio link reached linkOperational state.")
_CwrArq9ByteErrs_Type = Counter64
_CwrArq9ByteErrs_Object = MibTableColumn
cwrArq9ByteErrs = _CwrArq9ByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 4, 2, 1, 9),
    _CwrArq9ByteErrs_Type()
)
cwrArq9ByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrArq9ByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwrArq9ByteErrs.setDescription("This object identifies the number of consecutive 9 byte errors that were corrected since the the radio link reached linkOperational state.")
_CwrRadioFreqResGroup_ObjectIdentity = ObjectIdentity
cwrRadioFreqResGroup = _CwrRadioFreqResGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5)
)
_CwrRfTable_Object = MibTable
cwrRfTable = _CwrRfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cwrRfTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfTable.setDescription("This table contains information about the state of the radio frequency resources used by the radio link.")
_CwrRfEntry_Object = MibTableRow
cwrRfEntry = _CwrRfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1)
)
cwrRfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrRfIndex"),
)
if mibBuilder.loadTexts:
    cwrRfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfEntry.setDescription("This represents one entry in the cwrRfTable. This table is largely a read only table which provides details on the state of radio frequency resources available on the system. Physically each RF resource may be realized by one antenna and its associated control hardware. A single antenna and its associated electronics may act as more than 1 RF resource. When an RF resource acts as both a transmit and receive resource, the transmit and receive frequency ranges may overlap. It is indexed by the ifIndex and cwrRfIndex.")


class _CwrRfIndex_Type(Integer32):
    """Custom type cwrRfIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2),
    )


_CwrRfIndex_Type.__name__ = "Integer32"
_CwrRfIndex_Object = MibTableColumn
cwrRfIndex = _CwrRfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 1),
    _CwrRfIndex_Type()
)
cwrRfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrRfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfIndex.setDescription("This object, along with ifIndex, represents the index of this entry in the cwrRfTable.")


class _CwrRfResIndex_Type(Integer32):
    """Custom type cwrRfResIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrRfResIndex_Type.__name__ = "Integer32"
_CwrRfResIndex_Object = MibTableColumn
cwrRfResIndex = _CwrRfResIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 2),
    _CwrRfResIndex_Type()
)
cwrRfResIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfResIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfResIndex.setReference(" Refer to CwrRfEntityTable in CISCO-WIRELESS-EXP-MIB")
if mibBuilder.loadTexts:
    cwrRfResIndex.setDescription("This object represents the index into CwrRfEntityTable. This index identifies the radio frequency resource.")


class _CwrRFOpMode_Type(Integer32):
    """Custom type cwrRFOpMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("rxOnly", 0),
          ("txOnly", 1),
          ("rxAndTx", 2))
    )


_CwrRFOpMode_Type.__name__ = "Integer32"
_CwrRFOpMode_Object = MibTableColumn
cwrRFOpMode = _CwrRFOpMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 3),
    _CwrRFOpMode_Type()
)
cwrRFOpMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRFOpMode.setStatus("current")
if mibBuilder.loadTexts:
    cwrRFOpMode.setDescription("This object indicates if this RF resource is being used to either receive, transmit, or both.")


class _CwrTxFreqRangeMin_Type(Integer32):
    """Custom type cwrTxFreqRangeMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(215000, 582500),
    )


_CwrTxFreqRangeMin_Type.__name__ = "Integer32"
_CwrTxFreqRangeMin_Object = MibTableColumn
cwrTxFreqRangeMin = _CwrTxFreqRangeMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 4),
    _CwrTxFreqRangeMin_Type()
)
cwrTxFreqRangeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrTxFreqRangeMin.setStatus("current")
if mibBuilder.loadTexts:
    cwrTxFreqRangeMin.setUnits("10 kHz")
if mibBuilder.loadTexts:
    cwrTxFreqRangeMin.setDescription("This object represents the minimum frequency at which this RF resource can transmit.")


class _CwrTxFreqRangeMax_Type(Integer32):
    """Custom type cwrTxFreqRangeMax based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(215000, 582500),
    )


_CwrTxFreqRangeMax_Type.__name__ = "Integer32"
_CwrTxFreqRangeMax_Object = MibTableColumn
cwrTxFreqRangeMax = _CwrTxFreqRangeMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 5),
    _CwrTxFreqRangeMax_Type()
)
cwrTxFreqRangeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrTxFreqRangeMax.setStatus("current")
if mibBuilder.loadTexts:
    cwrTxFreqRangeMax.setUnits("10 kHz")
if mibBuilder.loadTexts:
    cwrTxFreqRangeMax.setDescription("This object represents the maximum frequency at which this RF resource can transmit.")


class _CwrRxFreqRangeMin_Type(Integer32):
    """Custom type cwrRxFreqRangeMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(215000, 582500),
    )


_CwrRxFreqRangeMin_Type.__name__ = "Integer32"
_CwrRxFreqRangeMin_Object = MibTableColumn
cwrRxFreqRangeMin = _CwrRxFreqRangeMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 6),
    _CwrRxFreqRangeMin_Type()
)
cwrRxFreqRangeMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRxFreqRangeMin.setStatus("current")
if mibBuilder.loadTexts:
    cwrRxFreqRangeMin.setUnits("10 kHz")
if mibBuilder.loadTexts:
    cwrRxFreqRangeMin.setDescription("This object represents the lowest transmission frequency this RF resource can receive.")


class _CwrRxFreqRangeMax_Type(Integer32):
    """Custom type cwrRxFreqRangeMax based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(215000, 582500),
    )


_CwrRxFreqRangeMax_Type.__name__ = "Integer32"
_CwrRxFreqRangeMax_Object = MibTableColumn
cwrRxFreqRangeMax = _CwrRxFreqRangeMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 7),
    _CwrRxFreqRangeMax_Type()
)
cwrRxFreqRangeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRxFreqRangeMax.setStatus("current")
if mibBuilder.loadTexts:
    cwrRxFreqRangeMax.setUnits("10 kHz")
if mibBuilder.loadTexts:
    cwrRxFreqRangeMax.setDescription("This object represents the highest transmission frequency that this RF resource can receive.")


class _CwrMinTxPower_Type(Integer32):
    """Custom type cwrMinTxPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-80, 33),
    )


_CwrMinTxPower_Type.__name__ = "Integer32"
_CwrMinTxPower_Object = MibTableColumn
cwrMinTxPower = _CwrMinTxPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 8),
    _CwrMinTxPower_Type()
)
cwrMinTxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrMinTxPower.setStatus("current")
if mibBuilder.loadTexts:
    cwrMinTxPower.setUnits("dBm Decibel milliwatts")
if mibBuilder.loadTexts:
    cwrMinTxPower.setDescription("This object represents the minimum power that the RF subsystem can supply the antenna.")


class _CwrMaxTxPower_Type(Integer32):
    """Custom type cwrMaxTxPower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-80, 33),
    )


_CwrMaxTxPower_Type.__name__ = "Integer32"
_CwrMaxTxPower_Object = MibTableColumn
cwrMaxTxPower = _CwrMaxTxPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 9),
    _CwrMaxTxPower_Type()
)
cwrMaxTxPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrMaxTxPower.setStatus("current")
if mibBuilder.loadTexts:
    cwrMaxTxPower.setUnits("dBm Decibel milliwatts")
if mibBuilder.loadTexts:
    cwrMaxTxPower.setDescription("This object represents the maximum power that the RF subsystem can supply the antenna.")
_CwrRfTxOscState_Type = CwrOscState
_CwrRfTxOscState_Object = MibTableColumn
cwrRfTxOscState = _CwrRfTxOscState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 10),
    _CwrRfTxOscState_Type()
)
cwrRfTxOscState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfTxOscState.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfTxOscState.setDescription("This object represents the state of the transmit oscillator. The oscillator must be in oscillatorOk(1) state for the system to function properly.")


class _CwrRfAntIndex_Type(Integer32):
    """Custom type cwrRfAntIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CwrRfAntIndex_Type.__name__ = "Integer32"
_CwrRfAntIndex_Object = MibTableColumn
cwrRfAntIndex = _CwrRfAntIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 11),
    _CwrRfAntIndex_Type()
)
cwrRfAntIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfAntIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfAntIndex.setDescription("This object represents the index into the cwrAntennaTable. This object may be 0 if the cwrAntennaTable is not available.")
_CwrRfRxOscState_Type = CwrOscState
_CwrRfRxOscState_Object = MibTableColumn
cwrRfRxOscState = _CwrRfRxOscState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 12),
    _CwrRfRxOscState_Type()
)
cwrRfRxOscState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfRxOscState.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfRxOscState.setDescription("This object represents the state of the receive oscillator. The oscillator must be in oscillatorOk(1) state for the system to function properly.")


class _CwrRfTemperature_Type(Integer32):
    """Custom type cwrRfTemperature based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-40, 100),
    )


_CwrRfTemperature_Type.__name__ = "Integer32"
_CwrRfTemperature_Object = MibTableColumn
cwrRfTemperature = _CwrRfTemperature_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 13),
    _CwrRfTemperature_Type()
)
cwrRfTemperature.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfTemperature.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfTemperature.setUnits("Degrees Centigrade")
if mibBuilder.loadTexts:
    cwrRfTemperature.setDescription("This object represents the current temperature of the RF unit.")


class _CwrRfSupplyVoltageState_Type(Integer32):
    """Custom type cwrRfSupplyVoltageState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("withinSpecification", 1),
          ("outsideSpecification", 2))
    )


_CwrRfSupplyVoltageState_Type.__name__ = "Integer32"
_CwrRfSupplyVoltageState_Object = MibTableColumn
cwrRfSupplyVoltageState = _CwrRfSupplyVoltageState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 14),
    _CwrRfSupplyVoltageState_Type()
)
cwrRfSupplyVoltageState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfSupplyVoltageState.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfSupplyVoltageState.setDescription("This object specifies whether the voltage supply to the RF unit is within specifications or not.")


class _CwrRfStatus_Type(Integer32):
    """Custom type cwrRfStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("online", 1),
          ("offline", 2))
    )


_CwrRfStatus_Type.__name__ = "Integer32"
_CwrRfStatus_Object = MibTableColumn
cwrRfStatus = _CwrRfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 15),
    _CwrRfStatus_Type()
)
cwrRfStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfStatus.setDescription("This object specifies whether the RF resource is functioning properly or not. If it is functioning properly then it will be online(1), else offline(2).")


class _CwrRfControlChannelStatus_Type(Integer32):
    """Custom type cwrRfControlChannelStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ok", 1),
          ("notOk", 2))
    )


_CwrRfControlChannelStatus_Type.__name__ = "Integer32"
_CwrRfControlChannelStatus_Object = MibTableColumn
cwrRfControlChannelStatus = _CwrRfControlChannelStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 16),
    _CwrRfControlChannelStatus_Type()
)
cwrRfControlChannelStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRfControlChannelStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfControlChannelStatus.setDescription("Each RF resource has an associated control channel. The control channel is used to send/receive control information to the RF resource. For the RF resouce to operate properly, the control channel must be established. This object indicates the status of the control channel ok(1) - RF resource may be controlled successfully notOk(2) - Cannot talk to the RF resource.")


class _CwrBurstSizeGroup_Type(OctetString):
    """Custom type cwrBurstSizeGroup based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_CwrBurstSizeGroup_Type.__name__ = "OctetString"
_CwrBurstSizeGroup_Object = MibTableColumn
cwrBurstSizeGroup = _CwrBurstSizeGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 1, 1, 17),
    _CwrBurstSizeGroup_Type()
)
cwrBurstSizeGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrBurstSizeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrBurstSizeGroup.setDescription("This object indicates the range or burst sizes supported by the ODU. This information is read from the ODU EEPROM. The user may set the cwrBurstSize MIB object in the cwrRadioPhyTable based on the value of this object.")
_CwrIntFreqTable_Object = MibTable
cwrIntFreqTable = _CwrIntFreqTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cwrIntFreqTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrIntFreqTable.setDescription("This table contains information about the state of the intermediate frequency subsystem on the wireless radio.")
_CwrIntFreqEntry_Object = MibTableRow
cwrIntFreqEntry = _CwrIntFreqEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 2, 1)
)
cwrIntFreqEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrIntFreqEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrIntFreqEntry.setDescription("This represents one entry in the cwrIntFreqTable. This table is largely a read only table which provides details on the state of the intermediate frequency subsystem available on the wireless radio.")
_CwrIfTxOscState_Type = CwrOscState
_CwrIfTxOscState_Object = MibTableColumn
cwrIfTxOscState = _CwrIfTxOscState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 2, 1, 1),
    _CwrIfTxOscState_Type()
)
cwrIfTxOscState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfTxOscState.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfTxOscState.setDescription("This object represents the state of the IF transmit oscillator. The oscillator must be in oscillatorOk(1) state for the system to function properly.")
_CwrIfRxOscState_Type = CwrOscState
_CwrIfRxOscState_Object = MibTableColumn
cwrIfRxOscState = _CwrIfRxOscState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 2, 1, 2),
    _CwrIfRxOscState_Type()
)
cwrIfRxOscState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfRxOscState.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfRxOscState.setDescription("This object represents the state of the IF receive oscillator. The oscillator must be in oscillatorOk(1) state for the system to function properly.")
_CwrIfRefOscState_Type = CwrOscState
_CwrIfRefOscState_Object = MibTableColumn
cwrIfRefOscState = _CwrIfRefOscState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 2, 1, 3),
    _CwrIfRefOscState_Type()
)
cwrIfRefOscState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfRefOscState.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfRefOscState.setDescription("This object represents the state of the IF reference oscillator. The oscillator must be in oscillatorOk(1) state for the system to function properly.")


class _CwrIfResIndex_Type(Integer32):
    """Custom type cwrIfResIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrIfResIndex_Type.__name__ = "Integer32"
_CwrIfResIndex_Object = MibTableColumn
cwrIfResIndex = _CwrIfResIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 2, 1, 4),
    _CwrIfResIndex_Type()
)
cwrIfResIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfResIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfResIndex.setReference(" Refer to CwrIntFreqEntityTable in CISCO-WIRELESS-EXP-MIB")
if mibBuilder.loadTexts:
    cwrIfResIndex.setDescription("This object represents the index into CwrIntFreqEntityTable. It identifies the intermediate frequency resource.")


class _CwrIfInpFreq_Type(Integer32):
    """Custom type cwrIfInpFreq based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 10000),
    )


_CwrIfInpFreq_Type.__name__ = "Integer32"
_CwrIfInpFreq_Object = MibTableColumn
cwrIfInpFreq = _CwrIfInpFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 2, 1, 5),
    _CwrIfInpFreq_Type()
)
cwrIfInpFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfInpFreq.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfInpFreq.setUnits("10 kHz")
if mibBuilder.loadTexts:
    cwrIfInpFreq.setDescription("This object represents the IF input frequency.")


class _CwrIfOutFreq_Type(Integer32):
    """Custom type cwrIfOutFreq based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(20000, 50000),
    )


_CwrIfOutFreq_Type.__name__ = "Integer32"
_CwrIfOutFreq_Object = MibTableColumn
cwrIfOutFreq = _CwrIfOutFreq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 5, 2, 1, 6),
    _CwrIfOutFreq_Type()
)
cwrIfOutFreq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrIfOutFreq.setStatus("current")
if mibBuilder.loadTexts:
    cwrIfOutFreq.setUnits("10 kHz")
if mibBuilder.loadTexts:
    cwrIfOutFreq.setDescription("This object represents the IF output frequency.")
_CwrRadioMetricsGroup_ObjectIdentity = ObjectIdentity
cwrRadioMetricsGroup = _CwrRadioMetricsGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6)
)
_CwrLinkMetricsThresholdTable_Object = MibTable
cwrLinkMetricsThresholdTable = _CwrLinkMetricsThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cwrLinkMetricsThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrLinkMetricsThresholdTable.setDescription("This table contains threshold values that are the trigger points for controlling the collection of the Link Metrics such as Codeword Errored Seconds and others.")
_CwrLinkMetricsThreshEntry_Object = MibTableRow
cwrLinkMetricsThreshEntry = _CwrLinkMetricsThreshEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1)
)
cwrLinkMetricsThreshEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrLinkMetricsThreshEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrLinkMetricsThreshEntry.setDescription("There exists one such entry for every interface in the ifTable which has an ifType of propWirelessP2P(157). Each of these entries are indexed by the value of ifIndex as defined in RFC2863.")
_CwrLinkCwESThresh_Type = Unsigned32
_CwrLinkCwESThresh_Object = MibTableColumn
cwrLinkCwESThresh = _CwrLinkCwESThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 1),
    _CwrLinkCwESThresh_Type()
)
cwrLinkCwESThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLinkCwESThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLinkCwESThresh.setDescription("If the number of Codeword Errors detected in a duration of 1 Operational second, is greater than this value then that second is counted as an Errored Second.")
_CwrLinkLowCwDSThresh_Type = Unsigned32
_CwrLinkLowCwDSThresh_Object = MibTableColumn
cwrLinkLowCwDSThresh = _CwrLinkLowCwDSThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 2),
    _CwrLinkLowCwDSThresh_Type()
)
cwrLinkLowCwDSThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLinkLowCwDSThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLinkLowCwDSThresh.setDescription("This object specifies low degraded second threshold. When the number of codeword errors detected are greater or equal than this value and less than cwrLinkHighCwDSThresh then that second is counted as a Codeword Degraded Second.")
_CwrLinkHighCwDSThresh_Type = Unsigned32
_CwrLinkHighCwDSThresh_Object = MibTableColumn
cwrLinkHighCwDSThresh = _CwrLinkHighCwDSThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 3),
    _CwrLinkHighCwDSThresh_Type()
)
cwrLinkHighCwDSThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLinkHighCwDSThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLinkHighCwDSThresh.setDescription("This object specifies high degraded second threshold. When then number of codeword errors detected are greater than this value then that second is counted as a Codeword Severely Errored Second.")
_CwrLinkCSESThresh_Type = Unsigned32
_CwrLinkCSESThresh_Object = MibTableColumn
cwrLinkCSESThresh = _CwrLinkCSESThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 4),
    _CwrLinkCSESThresh_Type()
)
cwrLinkCSESThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLinkCSESThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLinkCSESThresh.setDescription("When the number of severely errored codewords detected consecutively in one second equals this threshold value, the second is counted as a Consecutively Severely Errored Second.")
_CwrLink1HrESAlarmThresh_Type = Unsigned32
_CwrLink1HrESAlarmThresh_Object = MibTableColumn
cwrLink1HrESAlarmThresh = _CwrLink1HrESAlarmThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 5),
    _CwrLink1HrESAlarmThresh_Type()
)
cwrLink1HrESAlarmThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLink1HrESAlarmThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLink1HrESAlarmThresh.setDescription("This object specifies the one hour Codeword Error Second threshold. When the number of Codeword Error Seconds in a 1 Operational Hour period exceeds this limit cwrTrapLink1HrThresh trap will be generated. Time measurement starts after the first operational second.")
_CwrLink1HrSESAlarmThresh_Type = Unsigned32
_CwrLink1HrSESAlarmThresh_Object = MibTableColumn
cwrLink1HrSESAlarmThresh = _CwrLink1HrSESAlarmThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 6),
    _CwrLink1HrSESAlarmThresh_Type()
)
cwrLink1HrSESAlarmThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLink1HrSESAlarmThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLink1HrSESAlarmThresh.setDescription("This object specifies the one hour Codeword Severely Errored Seconds threshold. When the number of Codeword Severely Errored Seconds in a 1 Operational Hour period exceeds this limit cwrTrapLink1HrThresh trap will be generated. Time measurement starts after the first operational second.")
_CwrLink1HrCSESAlarmThresh_Type = Unsigned32
_CwrLink1HrCSESAlarmThresh_Object = MibTableColumn
cwrLink1HrCSESAlarmThresh = _CwrLink1HrCSESAlarmThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 7),
    _CwrLink1HrCSESAlarmThresh_Type()
)
cwrLink1HrCSESAlarmThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLink1HrCSESAlarmThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLink1HrCSESAlarmThresh.setDescription("This object specifies the one hour Codeword Consecutively Severely Errored Seconds threshold. When the number of Codeword Severely Errored Seconds in a 1 Operational Hour period exceeds this limit cwrTrapLink1HrThresh trap will be generated. Time measurement starts after the first operational second.")
_CwrLink1HrDCMAlarmThresh_Type = Unsigned32
_CwrLink1HrDCMAlarmThresh_Object = MibTableColumn
cwrLink1HrDCMAlarmThresh = _CwrLink1HrDCMAlarmThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 8),
    _CwrLink1HrDCMAlarmThresh_Type()
)
cwrLink1HrDCMAlarmThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLink1HrDCMAlarmThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLink1HrDCMAlarmThresh.setDescription("This object specifies the one hour Degraded Codeword Minute threshold. When the number of Degraded Codeword Minutes in a 1 Operational Hour period exceeds this limit cwrTrapLink1HrThresh trap will be generated. Time measurement starts after the first operational second.")
_CwrLink24HrESAlarmThresh_Type = Unsigned32
_CwrLink24HrESAlarmThresh_Object = MibTableColumn
cwrLink24HrESAlarmThresh = _CwrLink24HrESAlarmThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 9),
    _CwrLink24HrESAlarmThresh_Type()
)
cwrLink24HrESAlarmThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLink24HrESAlarmThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLink24HrESAlarmThresh.setDescription("This object specifies the 24 hour Codeword Error Second threshold. When the number of Codeword Error Seconds in a 24 Operational Hour period exceeds this limit cwrTrapLink24HrThresh trap will be generated. Time measurement starts after the first operational second.")
_CwrLink24HrSESAlarmThresh_Type = Unsigned32
_CwrLink24HrSESAlarmThresh_Object = MibTableColumn
cwrLink24HrSESAlarmThresh = _CwrLink24HrSESAlarmThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 10),
    _CwrLink24HrSESAlarmThresh_Type()
)
cwrLink24HrSESAlarmThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLink24HrSESAlarmThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLink24HrSESAlarmThresh.setDescription("This object specifies the one hour Codeword Severely Errored Seconds threshold. When the number of Codeword Severely Errored Seconds in a 1 Operational Hour period exceeds this limit cwrTrapLink24HrThresh trap will be generated. Time measurement starts after the first operational second.")
_CwrLink24HrCSESAlarmThresh_Type = Unsigned32
_CwrLink24HrCSESAlarmThresh_Object = MibTableColumn
cwrLink24HrCSESAlarmThresh = _CwrLink24HrCSESAlarmThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 11),
    _CwrLink24HrCSESAlarmThresh_Type()
)
cwrLink24HrCSESAlarmThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLink24HrCSESAlarmThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLink24HrCSESAlarmThresh.setDescription("This object specifies the one hour Codeword Consecutively Severely Errored Seconds threshold. When the number of Codeword Severely Errored Seconds in a 1 Operational Hour period exceeds this limit cwrTrapLink24HrThresh trap will be generated. Time measurement starts after the first operational second.")
_CwrLink24HrDCMAlarmThresh_Type = Unsigned32
_CwrLink24HrDCMAlarmThresh_Object = MibTableColumn
cwrLink24HrDCMAlarmThresh = _CwrLink24HrDCMAlarmThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 1, 1, 12),
    _CwrLink24HrDCMAlarmThresh_Type()
)
cwrLink24HrDCMAlarmThresh.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrLink24HrDCMAlarmThresh.setStatus("current")
if mibBuilder.loadTexts:
    cwrLink24HrDCMAlarmThresh.setDescription("This object specifies the one hour Degraded Codeword Minute threshold. When the number of Degraded Codeword Minutes in a 1 Operational Hour period exceeds this limit cwrTrapLink24HrThresh trap will be generated. Time measurement starts after the first operational second.")
_CwrCumulativeMetricsTable_Object = MibTable
cwrCumulativeMetricsTable = _CwrCumulativeMetricsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cwrCumulativeMetricsTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrCumulativeMetricsTable.setDescription("This table contains metrics used to measure the quality of the radio link identified by the ifIndex. The metrics in this table are cumulated since the last time the system powered up.")
_CwrCumulativeMetricsEntry_Object = MibTableRow
cwrCumulativeMetricsEntry = _CwrCumulativeMetricsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1)
)
cwrCumulativeMetricsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrCumulativeMetricsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrCumulativeMetricsEntry.setDescription("There exists one such entry for every interface in the ifTable which has an ifType of propWirelessP2P(157). Each of these entries are indexed by the value of ifIndex as defined in RFC2863.")
_CwrAvailableSeconds_Type = Counter32
_CwrAvailableSeconds_Object = MibTableColumn
cwrAvailableSeconds = _CwrAvailableSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 1),
    _CwrAvailableSeconds_Type()
)
cwrAvailableSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrAvailableSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwrAvailableSeconds.setDescription("This object represents the number of Available Seconds cumulated since the link was powered up. It is equal to: Error Free Seconds + Errored Seconds - Severely Errored Seconds.")
_CwrUnAvailableSeconds_Type = Counter32
_CwrUnAvailableSeconds_Object = MibTableColumn
cwrUnAvailableSeconds = _CwrUnAvailableSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 2),
    _CwrUnAvailableSeconds_Type()
)
cwrUnAvailableSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrUnAvailableSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwrUnAvailableSeconds.setDescription("This object represents the number of seconds that the link was not available for use. It is equal to: Severely Errored Seconds + Sync Loss Seconds.")
_CwrSyncLossSeconds_Type = Counter32
_CwrSyncLossSeconds_Object = MibTableColumn
cwrSyncLossSeconds = _CwrSyncLossSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 3),
    _CwrSyncLossSeconds_Type()
)
cwrSyncLossSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSyncLossSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwrSyncLossSeconds.setDescription("This object represents the number of Link Admin Up Seconds during which the radio link was out of sync with the remote end.")


class _CwrPctErrorFreeSeconds_Type(Gauge32):
    """Custom type cwrPctErrorFreeSeconds based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CwrPctErrorFreeSeconds_Type.__name__ = "Gauge32"
_CwrPctErrorFreeSeconds_Object = MibTableColumn
cwrPctErrorFreeSeconds = _CwrPctErrorFreeSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 4),
    _CwrPctErrorFreeSeconds_Type()
)
cwrPctErrorFreeSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrPctErrorFreeSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwrPctErrorFreeSeconds.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    cwrPctErrorFreeSeconds.setDescription("This object represents the ratio of cumulative Codeword Error Free Seconds (EFS) to Link Admin Up seconds, expressed as a percentage.")


class _CwrPctErroredSeconds_Type(Gauge32):
    """Custom type cwrPctErroredSeconds based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CwrPctErroredSeconds_Type.__name__ = "Gauge32"
_CwrPctErroredSeconds_Object = MibTableColumn
cwrPctErroredSeconds = _CwrPctErroredSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 5),
    _CwrPctErroredSeconds_Type()
)
cwrPctErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrPctErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwrPctErroredSeconds.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    cwrPctErroredSeconds.setDescription("This object represents the ratio of cumulative Codeword Errored Seconds (ES) to Link Admin Up seconds, expressed as a percentage.")


class _CwrPctSeverelyErroredSeconds_Type(Gauge32):
    """Custom type cwrPctSeverelyErroredSeconds based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CwrPctSeverelyErroredSeconds_Type.__name__ = "Gauge32"
_CwrPctSeverelyErroredSeconds_Object = MibTableColumn
cwrPctSeverelyErroredSeconds = _CwrPctSeverelyErroredSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 6),
    _CwrPctSeverelyErroredSeconds_Type()
)
cwrPctSeverelyErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrPctSeverelyErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwrPctSeverelyErroredSeconds.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    cwrPctSeverelyErroredSeconds.setDescription("This object represents the ratio of cumulative Codeword Severely Errored Seconds (SES) to Link Admin Up seconds, expressed as a percentage.")


class _CwrPctAvailSeconds_Type(Gauge32):
    """Custom type cwrPctAvailSeconds based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CwrPctAvailSeconds_Type.__name__ = "Gauge32"
_CwrPctAvailSeconds_Object = MibTableColumn
cwrPctAvailSeconds = _CwrPctAvailSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 7),
    _CwrPctAvailSeconds_Type()
)
cwrPctAvailSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrPctAvailSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwrPctAvailSeconds.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    cwrPctAvailSeconds.setDescription("This object represents the ratio of cumulative Available seconds to Link Admin Up seconds, expressed as a percentage.")


class _CwrPctCwDegradedMinutes_Type(Gauge32):
    """Custom type cwrPctCwDegradedMinutes based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CwrPctCwDegradedMinutes_Type.__name__ = "Gauge32"
_CwrPctCwDegradedMinutes_Object = MibTableColumn
cwrPctCwDegradedMinutes = _CwrPctCwDegradedMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 8),
    _CwrPctCwDegradedMinutes_Type()
)
cwrPctCwDegradedMinutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrPctCwDegradedMinutes.setStatus("current")
if mibBuilder.loadTexts:
    cwrPctCwDegradedMinutes.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    cwrPctCwDegradedMinutes.setDescription("This object represents the ratio of cumulative Codeword Degraded Minutes to Link Admin Up seconds, expressed as a percentage.")
_CwrSyncSuccessCount_Type = Counter32
_CwrSyncSuccessCount_Object = MibTableColumn
cwrSyncSuccessCount = _CwrSyncSuccessCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 9),
    _CwrSyncSuccessCount_Type()
)
cwrSyncSuccessCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSyncSuccessCount.setStatus("current")
if mibBuilder.loadTexts:
    cwrSyncSuccessCount.setDescription("This object represents number of times the radio link successfully synchronized with the far end.")
_CwrSyncFailureCount_Type = Counter32
_CwrSyncFailureCount_Object = MibTableColumn
cwrSyncFailureCount = _CwrSyncFailureCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 10),
    _CwrSyncFailureCount_Type()
)
cwrSyncFailureCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSyncFailureCount.setStatus("current")
if mibBuilder.loadTexts:
    cwrSyncFailureCount.setDescription("This object represents number of times the link attempted to synchronize with the far end but failed to.")
_CwrManagedSyncLoss_Type = Counter32
_CwrManagedSyncLoss_Object = MibTableColumn
cwrManagedSyncLoss = _CwrManagedSyncLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 11),
    _CwrManagedSyncLoss_Type()
)
cwrManagedSyncLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrManagedSyncLoss.setStatus("current")
if mibBuilder.loadTexts:
    cwrManagedSyncLoss.setDescription("This object represents number of times the radio link layer was shutdown by operator intervention or a higher layer protocol.")
_CwrAutomaticSyncLoss_Type = Counter32
_CwrAutomaticSyncLoss_Object = MibTableColumn
cwrAutomaticSyncLoss = _CwrAutomaticSyncLoss_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 12),
    _CwrAutomaticSyncLoss_Type()
)
cwrAutomaticSyncLoss.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrAutomaticSyncLoss.setStatus("current")
if mibBuilder.loadTexts:
    cwrAutomaticSyncLoss.setDescription("This object represents number of times the radio link was synchronized but lost synchronization with the remote end without manual or higher layer protocol layer intervention.")
_CwrLastSyncSuccessTime_Type = TimeInterval
_CwrLastSyncSuccessTime_Object = MibTableColumn
cwrLastSyncSuccessTime = _CwrLastSyncSuccessTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 13),
    _CwrLastSyncSuccessTime_Type()
)
cwrLastSyncSuccessTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrLastSyncSuccessTime.setStatus("current")
if mibBuilder.loadTexts:
    cwrLastSyncSuccessTime.setDescription("This object represents elapsed time since the radio link successfully synchronized with the remote end.")
_CwrLastSyncFailTime_Type = TimeInterval
_CwrLastSyncFailTime_Object = MibTableColumn
cwrLastSyncFailTime = _CwrLastSyncFailTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 14),
    _CwrLastSyncFailTime_Type()
)
cwrLastSyncFailTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrLastSyncFailTime.setStatus("current")
if mibBuilder.loadTexts:
    cwrLastSyncFailTime.setDescription("This object represents elapsed time since the radio link lost synchronization with the remote end.")
_CwrEffectivePhyDataRate_Type = Gauge32
_CwrEffectivePhyDataRate_Object = MibTableColumn
cwrEffectivePhyDataRate = _CwrEffectivePhyDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 15),
    _CwrEffectivePhyDataRate_Type()
)
cwrEffectivePhyDataRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrEffectivePhyDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cwrEffectivePhyDataRate.setDescription("This object represents the effective data throughput of this link while the link was synchronized.")


class _CwrPctEffectivePhyDataRate_Type(Gauge32):
    """Custom type cwrPctEffectivePhyDataRate based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10000),
    )


_CwrPctEffectivePhyDataRate_Type.__name__ = "Gauge32"
_CwrPctEffectivePhyDataRate_Object = MibTableColumn
cwrPctEffectivePhyDataRate = _CwrPctEffectivePhyDataRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 2, 1, 16),
    _CwrPctEffectivePhyDataRate_Type()
)
cwrPctEffectivePhyDataRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrPctEffectivePhyDataRate.setStatus("current")
if mibBuilder.loadTexts:
    cwrPctEffectivePhyDataRate.setUnits("0.01 percent")
if mibBuilder.loadTexts:
    cwrPctEffectivePhyDataRate.setDescription("This object represents the ratio of total error free codewords received to the total codewords received as a percentage.")
_Cwr24HrMetricsTable_Object = MibTable
cwr24HrMetricsTable = _Cwr24HrMetricsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3)
)
if mibBuilder.loadTexts:
    cwr24HrMetricsTable.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrMetricsTable.setDescription("This table contains metrics collected over the duration of 24 hours. This table is updated once every day for 32 days. Therefore, this table will have a maximum of 32 entries that provide cumulative status of the link, identified by ifIndex.")
_Cwr24HrMetricsEntry_Object = MibTableRow
cwr24HrMetricsEntry = _Cwr24HrMetricsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1)
)
cwr24HrMetricsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwr24HrMetricsIndex"),
)
if mibBuilder.loadTexts:
    cwr24HrMetricsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrMetricsEntry.setDescription("This represents one entry in the cwr24HrMetricsTable indexed by ifIndex and cwr24HrMetricsIndex. The first entry in the table (cwr24HrMetricsIndex = 1) represents the chronologically oldest data available.")


class _Cwr24HrMetricsIndex_Type(Integer32):
    """Custom type cwr24HrMetricsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_Cwr24HrMetricsIndex_Type.__name__ = "Integer32"
_Cwr24HrMetricsIndex_Object = MibTableColumn
cwr24HrMetricsIndex = _Cwr24HrMetricsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1, 1),
    _Cwr24HrMetricsIndex_Type()
)
cwr24HrMetricsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwr24HrMetricsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrMetricsIndex.setDescription("Each entry represents the sum of the metrics from the previous 24 hour entry + the 24 hour period immdeiately prior to the most recent update.")


class _Cwr24HrUpdateTime_Type(Integer32):
    """Custom type cwr24HrUpdateTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Cwr24HrUpdateTime_Type.__name__ = "Integer32"
_Cwr24HrUpdateTime_Object = MibTableColumn
cwr24HrUpdateTime = _Cwr24HrUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1, 2),
    _Cwr24HrUpdateTime_Type()
)
cwr24HrUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr24HrUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrUpdateTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwr24HrUpdateTime.setDescription("This object represents time in seconds since system power up at which time this entry was updated.")
_Cwr24HrErrorFreeSeconds_Type = CwrCwErrorFreeSecond
_Cwr24HrErrorFreeSeconds_Object = MibTableColumn
cwr24HrErrorFreeSeconds = _Cwr24HrErrorFreeSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1, 3),
    _Cwr24HrErrorFreeSeconds_Type()
)
cwr24HrErrorFreeSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr24HrErrorFreeSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrErrorFreeSeconds.setDescription("This object represents the cumulative Codeword Error Free Seconds (EFS) detected since link power up, captured at cwr24HrUpdateTime.")
_Cwr24HrErroredSeconds_Type = CwrCwErroredSecond
_Cwr24HrErroredSeconds_Object = MibTableColumn
cwr24HrErroredSeconds = _Cwr24HrErroredSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1, 4),
    _Cwr24HrErroredSeconds_Type()
)
cwr24HrErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr24HrErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrErroredSeconds.setDescription("This object represents the number of Codeword Error Seconds (ES) detected since link power up, captured at cwr24HrUpdateTime.")
_Cwr24HrSevErroredSeconds_Type = CwrCwSeverelyErroredSecond
_Cwr24HrSevErroredSeconds_Object = MibTableColumn
cwr24HrSevErroredSeconds = _Cwr24HrSevErroredSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1, 5),
    _Cwr24HrSevErroredSeconds_Type()
)
cwr24HrSevErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr24HrSevErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrSevErroredSeconds.setDescription("This object represents the number of Codeword Severely Error Seconds (SES) detected since link power up, captured at cwr24HrUpdateTime.")
_Cwr24HrConsecSvErrSeconds_Type = CwrCwConsecutiveSevErrSecond
_Cwr24HrConsecSvErrSeconds_Object = MibTableColumn
cwr24HrConsecSvErrSeconds = _Cwr24HrConsecSvErrSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1, 6),
    _Cwr24HrConsecSvErrSeconds_Type()
)
cwr24HrConsecSvErrSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr24HrConsecSvErrSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrConsecSvErrSeconds.setDescription("This object represents the number of Codeword Consecutively Severely Error Seconds (CSES) detected since link power up, captured at cwr24HrUpdateTime.")
_Cwr24HrDegradedMinutes_Type = CwrCwDegradedMinute
_Cwr24HrDegradedMinutes_Object = MibTableColumn
cwr24HrDegradedMinutes = _Cwr24HrDegradedMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1, 7),
    _Cwr24HrDegradedMinutes_Type()
)
cwr24HrDegradedMinutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr24HrDegradedMinutes.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrDegradedMinutes.setDescription("This object represents the number of Codeword Degraded Minutes (DM) detected since link power up, captured at cwr24HrUpdateTime.")
_Cwr24HrTotalErroredCodewords_Type = WirelessGauge64
_Cwr24HrTotalErroredCodewords_Object = MibTableColumn
cwr24HrTotalErroredCodewords = _Cwr24HrTotalErroredCodewords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1, 8),
    _Cwr24HrTotalErroredCodewords_Type()
)
cwr24HrTotalErroredCodewords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr24HrTotalErroredCodewords.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrTotalErroredCodewords.setDescription("This object represents the total number of errored codewords detected since link power up, captured at cwr24HrUpdateTime.")
_Cwr24HrTotalCodewords_Type = WirelessGauge64
_Cwr24HrTotalCodewords_Object = MibTableColumn
cwr24HrTotalCodewords = _Cwr24HrTotalCodewords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 3, 1, 9),
    _Cwr24HrTotalCodewords_Type()
)
cwr24HrTotalCodewords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr24HrTotalCodewords.setStatus("current")
if mibBuilder.loadTexts:
    cwr24HrTotalCodewords.setDescription("This object represents the total number of codewords received on this link since link power up, captured at cwr24HrUpdateTime.")
_Cwr1HrMetricsTable_Object = MibTable
cwr1HrMetricsTable = _Cwr1HrMetricsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4)
)
if mibBuilder.loadTexts:
    cwr1HrMetricsTable.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrMetricsTable.setDescription("This table contains metrics collected over the duration of one hour. This table will have a maximum of 24 entries providing cumulative status of the link, identified by ifIndex, over the past 24 hours. This table is updated once every hour.")
_Cwr1HrMetricsEntry_Object = MibTableRow
cwr1HrMetricsEntry = _Cwr1HrMetricsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1)
)
cwr1HrMetricsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwr1HrMetricsIndex"),
)
if mibBuilder.loadTexts:
    cwr1HrMetricsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrMetricsEntry.setDescription("This represents one entry in the cwr1HrMetricsTable indexed by ifIndex and cwr1HrMetricsIndex. The first entry in the table (cwr1HrMetricsIndex = 1) represents the chronologically oldest data available.")


class _Cwr1HrMetricsIndex_Type(Integer32):
    """Custom type cwr1HrMetricsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 24),
    )


_Cwr1HrMetricsIndex_Type.__name__ = "Integer32"
_Cwr1HrMetricsIndex_Object = MibTableColumn
cwr1HrMetricsIndex = _Cwr1HrMetricsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1, 1),
    _Cwr1HrMetricsIndex_Type()
)
cwr1HrMetricsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwr1HrMetricsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrMetricsIndex.setDescription("Each entry represents the sum of the metrics from the previous 1 hour entry + the 1 hour period immdeiately prior to the most recent update.")


class _Cwr1HrUpdateTime_Type(Integer32):
    """Custom type cwr1HrUpdateTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Cwr1HrUpdateTime_Type.__name__ = "Integer32"
_Cwr1HrUpdateTime_Object = MibTableColumn
cwr1HrUpdateTime = _Cwr1HrUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1, 2),
    _Cwr1HrUpdateTime_Type()
)
cwr1HrUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1HrUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrUpdateTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwr1HrUpdateTime.setDescription("This object represents time in seconds since system power up at which time this entry was updated.")
_Cwr1HrErrorFreeSeconds_Type = CwrCwErrorFreeSecond
_Cwr1HrErrorFreeSeconds_Object = MibTableColumn
cwr1HrErrorFreeSeconds = _Cwr1HrErrorFreeSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1, 3),
    _Cwr1HrErrorFreeSeconds_Type()
)
cwr1HrErrorFreeSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1HrErrorFreeSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrErrorFreeSeconds.setDescription("This object represents the cumulative Codeword Error Free Seconds (EFS) detected since link power up, captured at cwr1HrUpdateTime.")
_Cwr1HrErroredSeconds_Type = CwrCwErroredSecond
_Cwr1HrErroredSeconds_Object = MibTableColumn
cwr1HrErroredSeconds = _Cwr1HrErroredSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1, 4),
    _Cwr1HrErroredSeconds_Type()
)
cwr1HrErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1HrErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrErroredSeconds.setDescription("This object represents the cumulative Codeword Errored Seconds (ES) detected since link power up, captured at cwr1HrUpdateTime.")
_Cwr1HrSevErroredSeconds_Type = CwrCwSeverelyErroredSecond
_Cwr1HrSevErroredSeconds_Object = MibTableColumn
cwr1HrSevErroredSeconds = _Cwr1HrSevErroredSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1, 5),
    _Cwr1HrSevErroredSeconds_Type()
)
cwr1HrSevErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1HrSevErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrSevErroredSeconds.setDescription("This object represents the cumulative Codeword Severely Errored Seconds (SES) detected since link power up, captured at cwr1HrUpdateTime.")
_Cwr1HrConsecSvErrSeconds_Type = CwrCwConsecutiveSevErrSecond
_Cwr1HrConsecSvErrSeconds_Object = MibTableColumn
cwr1HrConsecSvErrSeconds = _Cwr1HrConsecSvErrSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1, 6),
    _Cwr1HrConsecSvErrSeconds_Type()
)
cwr1HrConsecSvErrSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1HrConsecSvErrSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrConsecSvErrSeconds.setDescription("This object represents the cumulative Codeword Consecutive Severely Errored Seconds (CSES) detected since link power up, captured at cwr1HrUpdateTime.")
_Cwr1HrDegradedMinutes_Type = CwrCwDegradedMinute
_Cwr1HrDegradedMinutes_Object = MibTableColumn
cwr1HrDegradedMinutes = _Cwr1HrDegradedMinutes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1, 7),
    _Cwr1HrDegradedMinutes_Type()
)
cwr1HrDegradedMinutes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1HrDegradedMinutes.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrDegradedMinutes.setDescription("This object represents the cumulative Codeword Degraded Minutes detected since link power up, captured at cwr1HrUpdateTime.")
_Cwr1HrErroredCodewords_Type = WirelessGauge64
_Cwr1HrErroredCodewords_Object = MibTableColumn
cwr1HrErroredCodewords = _Cwr1HrErroredCodewords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1, 8),
    _Cwr1HrErroredCodewords_Type()
)
cwr1HrErroredCodewords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1HrErroredCodewords.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrErroredCodewords.setDescription("This object represents the cumulative errored codewords detected since link power up, captured at cwr1HrUpdateTime.")
_Cwr1HrTotalCodewords_Type = WirelessGauge64
_Cwr1HrTotalCodewords_Object = MibTableColumn
cwr1HrTotalCodewords = _Cwr1HrTotalCodewords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 4, 1, 9),
    _Cwr1HrTotalCodewords_Type()
)
cwr1HrTotalCodewords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1HrTotalCodewords.setStatus("current")
if mibBuilder.loadTexts:
    cwr1HrTotalCodewords.setDescription("This object represents the cumulative total received codewords detected since link power up, captured at cwr1HrUpdateTime.")
_Cwr1MinMetricsTable_Object = MibTable
cwr1MinMetricsTable = _Cwr1MinMetricsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5)
)
if mibBuilder.loadTexts:
    cwr1MinMetricsTable.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinMetricsTable.setDescription("This table contains metrics collected over the duration of one minute. This table will have a maximum of 60 entries providing cumulative status of the link, identified by ifIndex, over the past 60 minutes. This table is updated once every minute.")
_Cwr1MinMetricsEntry_Object = MibTableRow
cwr1MinMetricsEntry = _Cwr1MinMetricsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1)
)
cwr1MinMetricsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwr1MinMetricsIndex"),
)
if mibBuilder.loadTexts:
    cwr1MinMetricsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinMetricsEntry.setDescription("This represents one entry in the cwr1MinMetricsTable indexed by ifIndex and cwr1MinMetricsIndex. The first entry in the table (cwr1MinMetricsIndex = 1) represents the chronologically oldest data available.")


class _Cwr1MinMetricsIndex_Type(Integer32):
    """Custom type cwr1MinMetricsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_Cwr1MinMetricsIndex_Type.__name__ = "Integer32"
_Cwr1MinMetricsIndex_Object = MibTableColumn
cwr1MinMetricsIndex = _Cwr1MinMetricsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1, 1),
    _Cwr1MinMetricsIndex_Type()
)
cwr1MinMetricsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwr1MinMetricsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinMetricsIndex.setDescription("Each entry represents the sum of the metrics from the previous 1 minute entry + the 1 minute period immdeiately prior to the most recent update.")


class _Cwr1MinUpdateTime_Type(Integer32):
    """Custom type cwr1MinUpdateTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Cwr1MinUpdateTime_Type.__name__ = "Integer32"
_Cwr1MinUpdateTime_Object = MibTableColumn
cwr1MinUpdateTime = _Cwr1MinUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1, 2),
    _Cwr1MinUpdateTime_Type()
)
cwr1MinUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1MinUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinUpdateTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwr1MinUpdateTime.setDescription("This object represents time in seconds since system power up at which time this entry was updated.")
_Cwr1MinErrorFreeSeconds_Type = CwrCwErrorFreeSecond
_Cwr1MinErrorFreeSeconds_Object = MibTableColumn
cwr1MinErrorFreeSeconds = _Cwr1MinErrorFreeSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1, 3),
    _Cwr1MinErrorFreeSeconds_Type()
)
cwr1MinErrorFreeSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1MinErrorFreeSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinErrorFreeSeconds.setDescription("This object represents the cumulative Codeword Error Free Seconds (EFS) detected since link power up, captured at cwr1MinUpdateTime.")
_Cwr1MinErroredSeconds_Type = CwrCwErroredSecond
_Cwr1MinErroredSeconds_Object = MibTableColumn
cwr1MinErroredSeconds = _Cwr1MinErroredSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1, 4),
    _Cwr1MinErroredSeconds_Type()
)
cwr1MinErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1MinErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinErroredSeconds.setDescription("This object represents the cumulative Codeword Errored Seconds (ES) detected since link power up, captured at cwr1MinUpdateTime.")
_Cwr1MinSevErroredSeconds_Type = CwrCwSeverelyErroredSecond
_Cwr1MinSevErroredSeconds_Object = MibTableColumn
cwr1MinSevErroredSeconds = _Cwr1MinSevErroredSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1, 5),
    _Cwr1MinSevErroredSeconds_Type()
)
cwr1MinSevErroredSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1MinSevErroredSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinSevErroredSeconds.setDescription("This object represents the cumulative Codeword Severely Errored Seconds (SES) detected since link power up, captured at cwr1MinUpdateTime.")
_Cwr1MinConsecSvCwErrSeconds_Type = CwrCwConsecutiveSevErrSecond
_Cwr1MinConsecSvCwErrSeconds_Object = MibTableColumn
cwr1MinConsecSvCwErrSeconds = _Cwr1MinConsecSvCwErrSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1, 6),
    _Cwr1MinConsecSvCwErrSeconds_Type()
)
cwr1MinConsecSvCwErrSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1MinConsecSvCwErrSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinConsecSvCwErrSeconds.setDescription("This object represents the cumulative Codeword Consecutively Severely Errored Seconds (CSES) detected since link power up, captured at cwr1MinUpdateTime.")
_Cwr1MinDegradedSeconds_Type = CwrCwDegradedSecond
_Cwr1MinDegradedSeconds_Object = MibTableColumn
cwr1MinDegradedSeconds = _Cwr1MinDegradedSeconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1, 7),
    _Cwr1MinDegradedSeconds_Type()
)
cwr1MinDegradedSeconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1MinDegradedSeconds.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinDegradedSeconds.setDescription("This object represents the cumulative Codeword Degraded Seconds (DS) detected since link power up, captured at cwr1MinUpdateTime.")
_Cwr1MinErroredCodewords_Type = WirelessGauge64
_Cwr1MinErroredCodewords_Object = MibTableColumn
cwr1MinErroredCodewords = _Cwr1MinErroredCodewords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1, 8),
    _Cwr1MinErroredCodewords_Type()
)
cwr1MinErroredCodewords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1MinErroredCodewords.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinErroredCodewords.setDescription("This object represents the cumulative errored codewords detected since link power up, captured at cwr1MinUpdateTime.")
_Cwr1MinCodewords_Type = WirelessGauge64
_Cwr1MinCodewords_Object = MibTableColumn
cwr1MinCodewords = _Cwr1MinCodewords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 5, 1, 9),
    _Cwr1MinCodewords_Type()
)
cwr1MinCodewords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1MinCodewords.setStatus("current")
if mibBuilder.loadTexts:
    cwr1MinCodewords.setDescription("This object represents the cumulative total received codewords detected since link power up, captured at cwr1MinUpdateTime.")
_Cwr1SecMetricsTable_Object = MibTable
cwr1SecMetricsTable = _Cwr1SecMetricsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6)
)
if mibBuilder.loadTexts:
    cwr1SecMetricsTable.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecMetricsTable.setDescription("This table contains metrics collected over a duration of 1 second. The data in this table is derived directly from the hardware. This table will have a maximum of 60 entries providing cumulative status of the link, identified by ifIndex, over the past 60 seconds. This table is updated once every second.")
_Cwr1SecMetricsEntry_Object = MibTableRow
cwr1SecMetricsEntry = _Cwr1SecMetricsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1)
)
cwr1SecMetricsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwr1SecIndex"),
)
if mibBuilder.loadTexts:
    cwr1SecMetricsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecMetricsEntry.setDescription("This represents one entry in the cwr1SecMetricsTable indexed by ifIndex and cwr1SecMetricsIndex. The first entry in the table (cwr1SecIndex = 1) represents the chronologically oldest data available.")


class _Cwr1SecIndex_Type(Integer32):
    """Custom type cwr1SecIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_Cwr1SecIndex_Type.__name__ = "Integer32"
_Cwr1SecIndex_Object = MibTableColumn
cwr1SecIndex = _Cwr1SecIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 1),
    _Cwr1SecIndex_Type()
)
cwr1SecIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwr1SecIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecIndex.setDescription("Each entry represents the sum of the metrics from the previous 1 second entry + the 1 second period immdeiately prior to the most recent update.")


class _Cwr1SecUpdateTime_Type(Integer32):
    """Custom type cwr1SecUpdateTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Cwr1SecUpdateTime_Type.__name__ = "Integer32"
_Cwr1SecUpdateTime_Object = MibTableColumn
cwr1SecUpdateTime = _Cwr1SecUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 2),
    _Cwr1SecUpdateTime_Type()
)
cwr1SecUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecUpdateTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwr1SecUpdateTime.setDescription("This object represents time in seconds since system power up at which time this entry was updated.")
_Cwr1SecRxCodewords_Type = WirelessGauge64
_Cwr1SecRxCodewords_Object = MibTableColumn
cwr1SecRxCodewords = _Cwr1SecRxCodewords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 3),
    _Cwr1SecRxCodewords_Type()
)
cwr1SecRxCodewords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecRxCodewords.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecRxCodewords.setDescription("This object represents the cumulative total number of codewords received by this radio link at the time this entry was updated.")
_Cwr1SecRSCodewordErrors_Type = WirelessGauge64
_Cwr1SecRSCodewordErrors_Object = MibTableColumn
cwr1SecRSCodewordErrors = _Cwr1SecRSCodewordErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 4),
    _Cwr1SecRSCodewordErrors_Type()
)
cwr1SecRSCodewordErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecRSCodewordErrors.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecRSCodewordErrors.setDescription("This object represents the cumulative uncorrectable codewords emitted by the Reed-Solomon error correction engine at the time this entry was updated. This is also called Pre ARQ codeword error.")
_Cwr1SecArqCodewordErrors_Type = Gauge32
_Cwr1SecArqCodewordErrors_Object = MibTableColumn
cwr1SecArqCodewordErrors = _Cwr1SecArqCodewordErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 5),
    _Cwr1SecArqCodewordErrors_Type()
)
cwr1SecArqCodewordErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecArqCodewordErrors.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecArqCodewordErrors.setDescription("This object represents the cumulative number of uncorrectable codewords consumed by the Automatic Repeat Query error correction engine at the time this entry was updated. This is also called as Post ARQ codeword error.")
_Cwr1SecRxRrCount_Type = Gauge32
_Cwr1SecRxRrCount_Object = MibTableColumn
cwr1SecRxRrCount = _Cwr1SecRxRrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 6),
    _Cwr1SecRxRrCount_Type()
)
cwr1SecRxRrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecRxRrCount.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecRxRrCount.setDescription("This represents the cumulative number of unique RR's (Retransmit Requests) received (from the remote end) at the time this entry was updated. The remote end issues a Retransmit Request if it receives an uncorrectable codeword.")
_Cwr1SecRxRrEventCount_Type = Gauge32
_Cwr1SecRxRrEventCount_Object = MibTableColumn
cwr1SecRxRrEventCount = _Cwr1SecRxRrEventCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 7),
    _Cwr1SecRxRrEventCount_Type()
)
cwr1SecRxRrEventCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecRxRrEventCount.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecRxRrEventCount.setDescription("This object represents the cumulative number of RRs (Retransmit Requests) that were serviced at the time this entry was updated.")
_Cwr1SecTxArqCount_Type = Gauge32
_Cwr1SecTxArqCount_Object = MibTableColumn
cwr1SecTxArqCount = _Cwr1SecTxArqCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 8),
    _Cwr1SecTxArqCount_Type()
)
cwr1SecTxArqCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecTxArqCount.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecTxArqCount.setDescription("This object represents cumulative number of unique ARQ's that were received by the transmit side of the local end at the time this entry was updated. This provides an indication of how error free the transmisisons of the local end of the link are from the the remote end's perspective.")
_Cwr1SecTxArqEventCount_Type = Gauge32
_Cwr1SecTxArqEventCount_Object = MibTableColumn
cwr1SecTxArqEventCount = _Cwr1SecTxArqEventCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 9),
    _Cwr1SecTxArqEventCount_Type()
)
cwr1SecTxArqEventCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecTxArqEventCount.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecTxArqEventCount.setDescription("This object represents cumulative number of ARQ's that were serviced at the time this entry was updated. A serviced ARQ results in a re-transmitted codeword.")
_Cwr1SecCorrectedSyncByteErrs_Type = Gauge32
_Cwr1SecCorrectedSyncByteErrs_Object = MibTableColumn
cwr1SecCorrectedSyncByteErrs = _Cwr1SecCorrectedSyncByteErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 10),
    _Cwr1SecCorrectedSyncByteErrs_Type()
)
cwr1SecCorrectedSyncByteErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecCorrectedSyncByteErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecCorrectedSyncByteErrs.setDescription("This object represents the cumulative number of corrected sync byte errors, at the time this entry was updated.")
_Cwr1SecConsecutiveCwErrs_Type = Gauge32
_Cwr1SecConsecutiveCwErrs_Object = MibTableColumn
cwr1SecConsecutiveCwErrs = _Cwr1SecConsecutiveCwErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 11),
    _Cwr1SecConsecutiveCwErrs_Type()
)
cwr1SecConsecutiveCwErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecConsecutiveCwErrs.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecConsecutiveCwErrs.setDescription("This object represents the size of the larget block of consecutive codeword errors received since this entry was last updated.")
_Cwr1SecPostARQGoodCodewords_Type = WirelessGauge64
_Cwr1SecPostARQGoodCodewords_Object = MibTableColumn
cwr1SecPostARQGoodCodewords = _Cwr1SecPostARQGoodCodewords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 6, 6, 1, 12),
    _Cwr1SecPostARQGoodCodewords_Type()
)
cwr1SecPostARQGoodCodewords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwr1SecPostARQGoodCodewords.setStatus("current")
if mibBuilder.loadTexts:
    cwr1SecPostARQGoodCodewords.setDescription("This object represents the cumulative number of error free codewords emitted by the Automatic Repeat Query error correction engine at the time this entry was updated. Also called as Post ARQ good codewords.")
_CwrRadioHistoryGroup_ObjectIdentity = ObjectIdentity
cwrRadioHistoryGroup = _CwrRadioHistoryGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7)
)
_CwrHistCtrlTable_Object = MibTable
cwrHistCtrlTable = _CwrHistCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cwrHistCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistCtrlTable.setDescription("This table contains information about histograms configured in hardware. When data is collected it will be stored in histogram bins as follows: All values (X < cwrStartBinValue) will be kept in the first histogram bin. Subsequent values will be distributed in the bins based on the cwrBinDelta. Last bin, will contain all values (X > (cwrStartBinValue + (cwrNumBins - 2) * cwrBinDelta)), i.e. any value that is greater than that may be stored in the last bin.")
_CwrHistCtrlEntry_Object = MibTableRow
cwrHistCtrlEntry = _CwrHistCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1)
)
cwrHistCtrlEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrHistIndex"),
)
if mibBuilder.loadTexts:
    cwrHistCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistCtrlEntry.setDescription("This represents one entry in the cwrHistogramTable. It is indexed by the ifIndex, cwrHistIndex.")


class _CwrHistIndex_Type(Integer32):
    """Custom type cwrHistIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrHistIndex_Type.__name__ = "Integer32"
_CwrHistIndex_Object = MibTableColumn
cwrHistIndex = _CwrHistIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 1),
    _CwrHistIndex_Type()
)
cwrHistIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrHistIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistIndex.setDescription("This object, along with ifIndex, is the index into this table and represents one entry in the table. The entry in this table for which cwrHistIndex = x is associated with the entry in cwrHistSummaryTable and the entry in cwrHistDataTable for which the index variable in those tables has the same value, x.")
_CwrHistClass_Type = CwrRadioSignalAttribute
_CwrHistClass_Object = MibTableColumn
cwrHistClass = _CwrHistClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 2),
    _CwrHistClass_Type()
)
cwrHistClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrHistClass.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistClass.setDescription("This object represents the attribute that is being histogrammed.")
_CwrRfResourceId_Type = CwrRFZeroIndex
_CwrRfResourceId_Object = MibTableColumn
cwrRfResourceId = _CwrRfResourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 3),
    _CwrRfResourceId_Type()
)
cwrRfResourceId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrRfResourceId.setStatus("current")
if mibBuilder.loadTexts:
    cwrRfResourceId.setDescription("This object identifies the RF resource for which this histogram specification applies. If this is 0, the agent will automatically use the most logical value for the specified cwrHistClass. If 0 has been specified then on reading this object the agent will return the RF resource id for which the histogram is being captured.")


class _CwrDspNumber_Type(Integer32):
    """Custom type cwrDspNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8),
    )


_CwrDspNumber_Type.__name__ = "Integer32"
_CwrDspNumber_Object = MibTableColumn
cwrDspNumber = _CwrDspNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 4),
    _CwrDspNumber_Type()
)
cwrDspNumber.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrDspNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwrDspNumber.setDescription("This object identifies the DSP on which to create the histogram. If 0 is specified then the agent will automatically use the most logical DSP for the specified cwrHistClass parameter. If 0 has been specified then on reading this object the agent will return the DSP number that is being used to capture this histogram.")


class _CwrStartBinValue_Type(Integer32):
    """Custom type cwrStartBinValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483647, 2147483647),
    )


_CwrStartBinValue_Type.__name__ = "Integer32"
_CwrStartBinValue_Object = MibTableColumn
cwrStartBinValue = _CwrStartBinValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 5),
    _CwrStartBinValue_Type()
)
cwrStartBinValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrStartBinValue.setStatus("current")
if mibBuilder.loadTexts:
    cwrStartBinValue.setDescription("This object represents the maximum of the values that will be collected in the first bin of the histogram. All values < cwrStartBinValue will be kept in the first histogram bin.")


class _CwrBinDelta_Type(Integer32):
    """Custom type cwrBinDelta based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 2147483647),
    )


_CwrBinDelta_Type.__name__ = "Integer32"
_CwrBinDelta_Object = MibTableColumn
cwrBinDelta = _CwrBinDelta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 6),
    _CwrBinDelta_Type()
)
cwrBinDelta.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrBinDelta.setStatus("current")
if mibBuilder.loadTexts:
    cwrBinDelta.setUnits("Powers of 2")
if mibBuilder.loadTexts:
    cwrBinDelta.setDescription("This object represents the range of values of the sampled data that should be accounted for in one histogram bin. For example all data samples between x..y (where y = x + cwrBinDelta - 1), will be counted and placed in the same bin.")


class _CwrNumHistBins_Type(Integer32):
    """Custom type cwrNumHistBins based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 508),
    )


_CwrNumHistBins_Type.__name__ = "Integer32"
_CwrNumHistBins_Object = MibTableColumn
cwrNumHistBins = _CwrNumHistBins_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 7),
    _CwrNumHistBins_Type()
)
cwrNumHistBins.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrNumHistBins.setStatus("current")
if mibBuilder.loadTexts:
    cwrNumHistBins.setDescription("This object represents total number of bins to be created for the histogram.")


class _CwrUpdateRate_Type(Integer32):
    """Custom type cwrUpdateRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrUpdateRate_Type.__name__ = "Integer32"
_CwrUpdateRate_Object = MibTableColumn
cwrUpdateRate = _CwrUpdateRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 8),
    _CwrUpdateRate_Type()
)
cwrUpdateRate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrUpdateRate.setStatus("current")
if mibBuilder.loadTexts:
    cwrUpdateRate.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrUpdateRate.setDescription("This object represents rate at which snapshots of the histogram will be available.")


class _CwrCollDuration_Type(Integer32):
    """Custom type cwrCollDuration based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrCollDuration_Type.__name__ = "Integer32"
_CwrCollDuration_Object = MibTableColumn
cwrCollDuration = _CwrCollDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 9),
    _CwrCollDuration_Type()
)
cwrCollDuration.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrCollDuration.setStatus("current")
if mibBuilder.loadTexts:
    cwrCollDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrCollDuration.setDescription("This object specifies the duration for which this histogram must be accumulated. After successfully accumulating data for this amount of time the collection stops and the cwrHistStatus changes to statusCaptured.")
_CwrOwnerId_Type = OwnerString
_CwrOwnerId_Object = MibTableColumn
cwrOwnerId = _CwrOwnerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 10),
    _CwrOwnerId_Type()
)
cwrOwnerId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrOwnerId.setStatus("current")
if mibBuilder.loadTexts:
    cwrOwnerId.setDescription("This object identifies management station that created this histogram specification.")


class _CwrHistBitShift_Type(Integer32):
    """Custom type cwrHistBitShift based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_CwrHistBitShift_Type.__name__ = "Integer32"
_CwrHistBitShift_Object = MibTableColumn
cwrHistBitShift = _CwrHistBitShift_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 11),
    _CwrHistBitShift_Type()
)
cwrHistBitShift.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrHistBitShift.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistBitShift.setDescription("This object represents the number of bits by which the signal count is right shifted before it is stored in the histogram bin. This provides a mechanism to uniformly scale the collected histogram to account for overflows.")


class _CwrHistToneSelection_Type(Integer32):
    """Custom type cwrHistToneSelection based on Integer32"""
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
        *(("cwrCirculate", 1),
          ("cwrAverage", 2),
          ("cwrSpecific", 3))
    )


_CwrHistToneSelection_Type.__name__ = "Integer32"
_CwrHistToneSelection_Object = MibTableColumn
cwrHistToneSelection = _CwrHistToneSelection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 12),
    _CwrHistToneSelection_Type()
)
cwrHistToneSelection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrHistToneSelection.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistToneSelection.setDescription("This object identifies which tone in a burst should be sampled for capturing the data. cwrCirculate(1): The successive tones will be used for every successive burst. cwrAverage(2): The value of every tone in a burst will be averaged. cwrspecific(3): The identified tone is used.")


class _CwrHistToneValue_Type(Integer32):
    """Custom type cwrHistToneValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 216),
    )


_CwrHistToneValue_Type.__name__ = "Integer32"
_CwrHistToneValue_Object = MibTableColumn
cwrHistToneValue = _CwrHistToneValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 13),
    _CwrHistToneValue_Type()
)
cwrHistToneValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrHistToneValue.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistToneValue.setDescription("If cwrHistToneSelection is cwrSpecificTone then this object identifies tone that should be used for sampling.")
_CwrHistAction_Type = CwrCollectionAction
_CwrHistAction_Object = MibTableColumn
cwrHistAction = _CwrHistAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 14),
    _CwrHistAction_Type()
)
cwrHistAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrHistAction.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistAction.setDescription("This object represents the action to be carried out on this histogram specification. If a histogram has been successfully captured then it must be cleared before an other capture may be initiated.")
_CwrHistStatus_Type = CwrCollectionStatus
_CwrHistStatus_Object = MibTableColumn
cwrHistStatus = _CwrHistStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 15),
    _CwrHistStatus_Type()
)
cwrHistStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrHistStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistStatus.setDescription("This object represents the current state of this histogram collection. Once the histogram collection is complete the status changes statusCaptured and the data is available for use. None of the parameters of a histogram specification may be modified when the specification is in statusInProgress. A statusCaptured or statusStopped histogram must be actionClear'ed before another histogram specification may be started. The histogram may be read accurately between the cwrUpdateRate intervals. If the read spans across the update time data from the previous and current updates can be mingled.")
_CwrHistRowStatus_Type = RowStatus
_CwrHistRowStatus_Object = MibTableColumn
cwrHistRowStatus = _CwrHistRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 16),
    _CwrHistRowStatus_Type()
)
cwrHistRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrHistRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistRowStatus.setDescription("This object may be used to create or delete a histogram control specification.")
_CwrHistPeriodicSum_Type = TruthValue
_CwrHistPeriodicSum_Object = MibTableColumn
cwrHistPeriodicSum = _CwrHistPeriodicSum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 1, 1, 17),
    _CwrHistPeriodicSum_Type()
)
cwrHistPeriodicSum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrHistPeriodicSum.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistPeriodicSum.setDescription("The histogram data is updated every cwrUpdateRate seconds. When this object is set to true(1), the latest histogram data set is summed with the previous histogram data set and the cwrHistSummaryTable will reflect cumulative values. When set to false(2), only the latest data set is made available and the cwrHistSummarytable will reflect the latest values.")
_CwrHistSummaryTable_Object = MibTable
cwrHistSummaryTable = _CwrHistSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cwrHistSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistSummaryTable.setDescription("This table contains histogram Summary collected based on the specifications in the cwrHistCtrlTable.")
_CwrHistSummaryEntry_Object = MibTableRow
cwrHistSummaryEntry = _CwrHistSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 2, 1)
)
cwrHistSummaryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrHistIndex"),
)
if mibBuilder.loadTexts:
    cwrHistSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistSummaryEntry.setDescription("This represents one entry in the cwrHistSummaryTable. It is indexed by the ifIndex and cwrHistIndex.")


class _CwrHistUpdateTime_Type(Integer32):
    """Custom type cwrHistUpdateTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrHistUpdateTime_Type.__name__ = "Integer32"
_CwrHistUpdateTime_Object = MibTableColumn
cwrHistUpdateTime = _CwrHistUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 2, 1, 1),
    _CwrHistUpdateTime_Type()
)
cwrHistUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrHistUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistUpdateTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrHistUpdateTime.setDescription("This object represents the time in seconds since power up when this histogram snapshot was retrieved from the hardware.")


class _CwrHistMin_Type(Integer32):
    """Custom type cwrHistMin based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CwrHistMin_Type.__name__ = "Integer32"
_CwrHistMin_Object = MibTableColumn
cwrHistMin = _CwrHistMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 2, 1, 2),
    _CwrHistMin_Type()
)
cwrHistMin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrHistMin.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistMin.setDescription("This object represents the minimum value of the data sample seen for this histogram.")


class _CwrHistMax_Type(Integer32):
    """Custom type cwrHistMax based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CwrHistMax_Type.__name__ = "Integer32"
_CwrHistMax_Object = MibTableColumn
cwrHistMax = _CwrHistMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 2, 1, 3),
    _CwrHistMax_Type()
)
cwrHistMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrHistMax.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistMax.setDescription("This object represents the maximum value of the data sample seen for this histogram.")


class _CwrHistMean_Type(Integer32):
    """Custom type cwrHistMean based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CwrHistMean_Type.__name__ = "Integer32"
_CwrHistMean_Object = MibTableColumn
cwrHistMean = _CwrHistMean_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 2, 1, 4),
    _CwrHistMean_Type()
)
cwrHistMean.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrHistMean.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistMean.setDescription("This object represents the arithemetic mean of the data sample values for this histogram.")
_CwrHistDataTable_Object = MibTable
cwrHistDataTable = _CwrHistDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 3)
)
if mibBuilder.loadTexts:
    cwrHistDataTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistDataTable.setDescription("This table contains histogram values collected based on the specifications in the cwrHistCtrlTable.")
_CwrHistDataEntry_Object = MibTableRow
cwrHistDataEntry = _CwrHistDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 3, 1)
)
cwrHistDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrHistIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrHistBinIndex"),
)
if mibBuilder.loadTexts:
    cwrHistDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistDataEntry.setDescription("This represents one entry in the cwrHistDataTable. It is indexed by the ifIndex and cwrHistIndex and cwrHistBinIndex.")


class _CwrHistBinIndex_Type(Integer32):
    """Custom type cwrHistBinIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 508),
    )


_CwrHistBinIndex_Type.__name__ = "Integer32"
_CwrHistBinIndex_Object = MibTableColumn
cwrHistBinIndex = _CwrHistBinIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 3, 1, 1),
    _CwrHistBinIndex_Type()
)
cwrHistBinIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrHistBinIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrHistBinIndex.setDescription("This object represents the histogram bin number for the value in cwrValue.")


class _CwrValue_Type(Integer32):
    """Custom type cwrValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CwrValue_Type.__name__ = "Integer32"
_CwrValue_Object = MibTableColumn
cwrValue = _CwrValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 7, 3, 1, 2),
    _CwrValue_Type()
)
cwrValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrValue.setStatus("current")
if mibBuilder.loadTexts:
    cwrValue.setDescription("This object represents the value in the histogram bin cwrHistBinIndex.")
_CwrRadioTimelineGroup_ObjectIdentity = ObjectIdentity
cwrRadioTimelineGroup = _CwrRadioTimelineGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8)
)
_CwrThresholdTable_Object = MibTable
cwrThresholdTable = _CwrThresholdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cwrThresholdTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrThresholdTable.setDescription("This table provides facilities to establish thresholds for the radio signals analyzed on the radio interface. A threshold identified in this table may be used to trigger a timeline capture in the cwrTlTable.")
_CwrThresholdEntry_Object = MibTableRow
cwrThresholdEntry = _CwrThresholdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1)
)
cwrThresholdEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrThreshIndex"),
)
if mibBuilder.loadTexts:
    cwrThresholdEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrThresholdEntry.setDescription("This represents one entry in the cwrThresholdTable.")


class _CwrThreshIndex_Type(Integer32):
    """Custom type cwrThreshIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrThreshIndex_Type.__name__ = "Integer32"
_CwrThreshIndex_Object = MibTableColumn
cwrThreshIndex = _CwrThreshIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1, 1),
    _CwrThreshIndex_Type()
)
cwrThreshIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrThreshIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrThreshIndex.setDescription("This object, along with ifIndex, identifies this entry.")
_CwrThreshAttribute_Type = CwrRadioSignalAttribute
_CwrThreshAttribute_Object = MibTableColumn
cwrThreshAttribute = _CwrThreshAttribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1, 2),
    _CwrThreshAttribute_Type()
)
cwrThreshAttribute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrThreshAttribute.setStatus("current")
if mibBuilder.loadTexts:
    cwrThreshAttribute.setDescription("This represents the attribute of a radio link which needs to be thresholded. For each of these attributes, the cwrThreshType identifies the type of change to monitor. When that threshold is exceeded a Trap with appropriate parameters will be generated.")
_CwrThreshType_Type = CwrThreshLimitType
_CwrThreshType_Object = MibTableColumn
cwrThreshType = _CwrThreshType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1, 3),
    _CwrThreshType_Type()
)
cwrThreshType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrThreshType.setStatus("current")
if mibBuilder.loadTexts:
    cwrThreshType.setDescription("This object represents the kind of change that needs to be monitored for the cwrThreshAttribute. An event is generated when the following condition is met.")
_CwrThreshAntId_Type = CwrRFZeroIndex
_CwrThreshAntId_Object = MibTableColumn
cwrThreshAntId = _CwrThreshAntId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1, 4),
    _CwrThreshAntId_Type()
)
cwrThreshAntId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrThreshAntId.setStatus("current")
if mibBuilder.loadTexts:
    cwrThreshAntId.setDescription("This object identifies the RF resource for which this threshold should be defined.")


class _CwrThreshValue_Type(Integer32):
    """Custom type cwrThreshValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483647, 2147483647),
    )


_CwrThreshValue_Type.__name__ = "Integer32"
_CwrThreshValue_Object = MibTableColumn
cwrThreshValue = _CwrThreshValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1, 5),
    _CwrThreshValue_Type()
)
cwrThreshValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrThreshValue.setStatus("current")
if mibBuilder.loadTexts:
    cwrThreshValue.setDescription("This object represents the value to be compared against. The cwrThreshType determines the way in which it is used. It is used as follows: if cwrThreshType is .. highThresh : Notify if data sample exceeds the cwrThreshValue. lowThresh : Notify if data sample recedes below the cwrThreshValue. upChange : Notify if data sample increases by more than cwrThreshValue. downChange : Notify if data sample decreases by more than cwrThreshValue. upLimit : Notify if data sample crosses cwrThreshValue while increasing in value. lowLimit : Notify if data sample crosses cwrThreshValue while decreasing in value.")
_CwrThreshHysteresisTime_Type = TimeInterval
_CwrThreshHysteresisTime_Object = MibTableColumn
cwrThreshHysteresisTime = _CwrThreshHysteresisTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1, 6),
    _CwrThreshHysteresisTime_Type()
)
cwrThreshHysteresisTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrThreshHysteresisTime.setStatus("current")
if mibBuilder.loadTexts:
    cwrThreshHysteresisTime.setDescription("When radio signals oscillate around threshold values, they potentially flood the system with notifications. This object specifies the amount of time to wait before sending an identical notification if the oscillations continue. Notifications are not generated due to any threshold value which is reached/exceeded/crossed/etc. during this wait time")
_CwrThreshLimitTime_Type = TimeInterval
_CwrThreshLimitTime_Object = MibTableColumn
cwrThreshLimitTime = _CwrThreshLimitTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1, 7),
    _CwrThreshLimitTime_Type()
)
cwrThreshLimitTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrThreshLimitTime.setStatus("current")
if mibBuilder.loadTexts:
    cwrThreshLimitTime.setDescription("This object specifies the amount of time for which the radio signal should stabilize before a trap is sent to indicate that the radio signal has stabilized.")


class _CwrThreshDspNum_Type(Integer32):
    """Custom type cwrThreshDspNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_CwrThreshDspNum_Type.__name__ = "Integer32"
_CwrThreshDspNum_Object = MibTableColumn
cwrThreshDspNum = _CwrThreshDspNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1, 8),
    _CwrThreshDspNum_Type()
)
cwrThreshDspNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrThreshDspNum.setStatus("current")
if mibBuilder.loadTexts:
    cwrThreshDspNum.setDescription("This object indicates the DSP used to monitor this threshold.")
_CwrThreshRowStatus_Type = RowStatus
_CwrThreshRowStatus_Object = MibTableColumn
cwrThreshRowStatus = _CwrThreshRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 1, 1, 9),
    _CwrThreshRowStatus_Type()
)
cwrThreshRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrThreshRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrThreshRowStatus.setDescription("This object represents the status of this threshold entry. It may be used to create a new threshold specification. For every cwrThreshAttrClass one threshold of cwrThreshType on one DSP may be created.")
_CwrTlCtrlTable_Object = MibTable
cwrTlCtrlTable = _CwrTlCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2)
)
if mibBuilder.loadTexts:
    cwrTlCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlCtrlTable.setDescription("This table contains information about timelines configured in hardware. The number of data values captured for each timeline is configured by setting the variable cwrTlNumDataValues. The captured data values can be retreived by reading the cwrTlDataTable.")
_CwrTlCtrlEntry_Object = MibTableRow
cwrTlCtrlEntry = _CwrTlCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1)
)
cwrTlCtrlEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrTlIndex"),
)
if mibBuilder.loadTexts:
    cwrTlCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlCtrlEntry.setDescription("This represents one entry in the cwrTlCtrlTable. It is indexed by the ifIndex, cwrTlClass, cwrRfResourceId, cwrTlDspNum.")


class _CwrTlIndex_Type(Integer32):
    """Custom type cwrTlIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrTlIndex_Type.__name__ = "Integer32"
_CwrTlIndex_Object = MibTableColumn
cwrTlIndex = _CwrTlIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 1),
    _CwrTlIndex_Type()
)
cwrTlIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrTlIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlIndex.setDescription("This object, along with ifIndex, is the index into this table and represents one entry in the table. The entry in this table for which cwrTlIndex = x is associated with the entry in cwrTlSummaryTable and the entry in cwrTlDataTable for which the index variable in those tables has the same value, x.")
_CwrTlClass_Type = CwrRadioSignalAttribute
_CwrTlClass_Object = MibTableColumn
cwrTlClass = _CwrTlClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 2),
    _CwrTlClass_Type()
)
cwrTlClass.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlClass.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlClass.setDescription("This object represents the attribute for which a timline capture is requested. When a timeline is requested, cwrTlNumDataValues worth of data will be captured.")
_CwrTlRfResourceId_Type = CwrRFZeroIndex
_CwrTlRfResourceId_Object = MibTableColumn
cwrTlRfResourceId = _CwrTlRfResourceId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 3),
    _CwrTlRfResourceId_Type()
)
cwrTlRfResourceId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlRfResourceId.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlRfResourceId.setDescription("This object identifies the RF resource for which this timeline specification applies. If this is 0 then the agent will automatically the most logical value for the specified cwrHistClass. If 0 has been specified then on reading this object the agent will return the RF resource id for which the timeline is being captured.")


class _CwrTlDspNum_Type(Integer32):
    """Custom type cwrTlDspNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 8),
    )


_CwrTlDspNum_Type.__name__ = "Integer32"
_CwrTlDspNum_Object = MibTableColumn
cwrTlDspNum = _CwrTlDspNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 4),
    _CwrTlDspNum_Type()
)
cwrTlDspNum.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlDspNum.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlDspNum.setDescription("This object identifies the DSP on which this timeline needs to be captures. If 0 is specified then the agent will automatically use the most logical DSP for the specified cwrTlClass parameter. If 0 has been specified on create then on reading this object the agent will return the DSP number that is being used to capture this timeline.")


class _CwrTlNumDataValues_Type(Integer32):
    """Custom type cwrTlNumDataValues based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrTlNumDataValues_Type.__name__ = "Integer32"
_CwrTlNumDataValues_Object = MibTableColumn
cwrTlNumDataValues = _CwrTlNumDataValues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 5),
    _CwrTlNumDataValues_Type()
)
cwrTlNumDataValues.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlNumDataValues.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlNumDataValues.setUnits("number of data values")
if mibBuilder.loadTexts:
    cwrTlNumDataValues.setDescription("This object indicates the number of data values to be captured for this timeline. The captured data can be viewed by reading the cwrTlDataTable.")


class _CwrTlDecimationFactor_Type(Integer32):
    """Custom type cwrTlDecimationFactor based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CwrTlDecimationFactor_Type.__name__ = "Integer32"
_CwrTlDecimationFactor_Object = MibTableColumn
cwrTlDecimationFactor = _CwrTlDecimationFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 6),
    _CwrTlDecimationFactor_Type()
)
cwrTlDecimationFactor.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlDecimationFactor.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlDecimationFactor.setDescription("This object represents the number of successive data samples to be added and returned. This enables larger data sets to be captured even with limited cwrTlNumDataValues.")


class _CwrTlPreSumShift_Type(Integer32):
    """Custom type cwrTlPreSumShift based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32),
    )


_CwrTlPreSumShift_Type.__name__ = "Integer32"
_CwrTlPreSumShift_Object = MibTableColumn
cwrTlPreSumShift = _CwrTlPreSumShift_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 7),
    _CwrTlPreSumShift_Type()
)
cwrTlPreSumShift.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlPreSumShift.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlPreSumShift.setDescription("This object represents the number of bits by which the raw data data should be right shifted before applying cwrTlDecimationFactor. This provides a mechanims of controlling overflow due to summation.")


class _CwrTlToneSelection_Type(Integer32):
    """Custom type cwrTlToneSelection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("cwrCirculate", 1),
          ("cwrAverage", 2),
          ("cwrSpecific", 3))
    )


_CwrTlToneSelection_Type.__name__ = "Integer32"
_CwrTlToneSelection_Object = MibTableColumn
cwrTlToneSelection = _CwrTlToneSelection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 8),
    _CwrTlToneSelection_Type()
)
cwrTlToneSelection.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlToneSelection.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlToneSelection.setDescription("This object identifies which tone in a burst should be used to sample data for the timeline. cwrCirculate(1): The successive tone will be used for every successive burst. cwrAverage(2): The value of every tone in a burst will be averaged. cwrspecific(3): The identified tone is used. DEFVAL { cwrAverage }")


class _CwrTlToneValue_Type(Integer32):
    """Custom type cwrTlToneValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 216),
    )


_CwrTlToneValue_Type.__name__ = "Integer32"
_CwrTlToneValue_Object = MibTableColumn
cwrTlToneValue = _CwrTlToneValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 9),
    _CwrTlToneValue_Type()
)
cwrTlToneValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlToneValue.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlToneValue.setDescription("If cwrTlToneSelection is cwrSpecificTone then this object identifies the tone that should be used for sampling.")


class _CwrTlThreshIndex_Type(Integer32):
    """Custom type cwrTlThreshIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CwrTlThreshIndex_Type.__name__ = "Integer32"
_CwrTlThreshIndex_Object = MibTableColumn
cwrTlThreshIndex = _CwrTlThreshIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 10),
    _CwrTlThreshIndex_Type()
)
cwrTlThreshIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlThreshIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlThreshIndex.setDescription("This object specifies the index of the threshold that when triggered will start the data capture for this timeline. For a timeline data capture to be triggered by a threshold, the threshold must be defined on the same DSP as the timeline. If cwrTlThreshIndex is 0 then there is no threshold associated with this timeline and the data samples are captured and returned immediately. If cwrTlThresIndex is not 0, then the data samples are captured when the threshold fires.")
_CwrTlAction_Type = CwrCollectionAction
_CwrTlAction_Object = MibTableColumn
cwrTlAction = _CwrTlAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 11),
    _CwrTlAction_Type()
)
cwrTlAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlAction.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlAction.setDescription("This object represents the action to be carried out on this timeline specification. If a timeline has been successfully captured then it must be cleared before an other capture may be initiated.")
_CwrTlStatus_Type = CwrCollectionStatus
_CwrTlStatus_Object = MibTableColumn
cwrTlStatus = _CwrTlStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 12),
    _CwrTlStatus_Type()
)
cwrTlStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrTlStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlStatus.setDescription("This object represents the current state of this timeline collection. Once the timeline collection is complete the status changes statusCaptured and the data is available for use. None of the parameters of a timeline specification may be modified when the specification is in statusInProgress. A statusCaptured or statusStopped histogram must be actionClear'ed before another timeline specification may be started.")


class _CwrTlPostTrigBufMgmt_Type(Integer32):
    """Custom type cwrTlPostTrigBufMgmt based on Integer32"""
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


_CwrTlPostTrigBufMgmt_Type.__name__ = "Integer32"
_CwrTlPostTrigBufMgmt_Object = MibTableColumn
cwrTlPostTrigBufMgmt = _CwrTlPostTrigBufMgmt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 13),
    _CwrTlPostTrigBufMgmt_Type()
)
cwrTlPostTrigBufMgmt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlPostTrigBufMgmt.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlPostTrigBufMgmt.setDescription("Once a trigger fires, this object determines which portion of the collected data to capture for use. If it is: preTrigger(1) : Then most of the data collected prior to trigger is captured. postTrigger(2): Then most of the data collected after the trigger is captured.")
_CwrTlRowStatus_Type = RowStatus
_CwrTlRowStatus_Object = MibTableColumn
cwrTlRowStatus = _CwrTlRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 2, 1, 14),
    _CwrTlRowStatus_Type()
)
cwrTlRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrTlRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlRowStatus.setDescription("This object may be used to create or delete a timeline control specification. Once created data sampling starts based on the value of cwrTlAction. The data capture depends on the value of cwrTlThreshIndex. The actual data is collected based on the cwrTlThreshIndex, if cwrTlThreshIndex is 0 then there is no stop trigger associated with this timeline and the data samples are captured and returned immediately. If cwrTlThresIndex is not 0, then the data samples are captured when the threshold fires.")
_CwrTlSummaryTable_Object = MibTable
cwrTlSummaryTable = _CwrTlSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 3)
)
if mibBuilder.loadTexts:
    cwrTlSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlSummaryTable.setDescription("This table contains Timeline Summary collected based on the specifications in the cwrTlCtrlTable.")
_CwrTlSummaryEntry_Object = MibTableRow
cwrTlSummaryEntry = _CwrTlSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 3, 1)
)
cwrTlSummaryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrTlIndex"),
)
if mibBuilder.loadTexts:
    cwrTlSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlSummaryEntry.setDescription("This represents one entry in the cwrTlSummaryTable. It is indexed by the ifIndex and cwrTlIndex.")


class _CwrTlUpdateTime_Type(Integer32):
    """Custom type cwrTlUpdateTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrTlUpdateTime_Type.__name__ = "Integer32"
_CwrTlUpdateTime_Object = MibTableColumn
cwrTlUpdateTime = _CwrTlUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 3, 1, 1),
    _CwrTlUpdateTime_Type()
)
cwrTlUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrTlUpdateTime.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlUpdateTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cwrTlUpdateTime.setDescription("This object represents the time in seconds since power up when this timeline capture was completed.")


class _CwrTlNumValues_Type(Integer32):
    """Custom type cwrTlNumValues based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CwrTlNumValues_Type.__name__ = "Integer32"
_CwrTlNumValues_Object = MibTableColumn
cwrTlNumValues = _CwrTlNumValues_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 3, 1, 2),
    _CwrTlNumValues_Type()
)
cwrTlNumValues.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrTlNumValues.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlNumValues.setDescription("This object represents the number of values available in the timeline.")


class _CwrTlTriggerLoc_Type(Integer32):
    """Custom type cwrTlTriggerLoc based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrTlTriggerLoc_Type.__name__ = "Integer32"
_CwrTlTriggerLoc_Object = MibTableColumn
cwrTlTriggerLoc = _CwrTlTriggerLoc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 3, 1, 3),
    _CwrTlTriggerLoc_Type()
)
cwrTlTriggerLoc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrTlTriggerLoc.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlTriggerLoc.setDescription("This object contains the value of cwrTlValueIndex which represents the entry in the cwrTlDataTable that caused the stop trigger to fire, thereby resulting in this timeline to be collected.")
_CwrTlDataTable_Object = MibTable
cwrTlDataTable = _CwrTlDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 4)
)
if mibBuilder.loadTexts:
    cwrTlDataTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlDataTable.setDescription("This table contains data values collected for the timelines specified in the cwrTlCtrlTable. The number of data values displayed for each timeline is determined by the value specified for cwrTlNumDataValues in cwrTlCtrlTable.")
_CwrTlDataEntry_Object = MibTableRow
cwrTlDataEntry = _CwrTlDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 4, 1)
)
cwrTlDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrTlIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrTlValueIndex"),
)
if mibBuilder.loadTexts:
    cwrTlDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlDataEntry.setDescription("This represents one entry in the cwrTlDataTable. It is indexed by ifIndex, cwrTlIndex, and cwrTlValueIndex.")


class _CwrTlValueIndex_Type(Integer32):
    """Custom type cwrTlValueIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrTlValueIndex_Type.__name__ = "Integer32"
_CwrTlValueIndex_Object = MibTableColumn
cwrTlValueIndex = _CwrTlValueIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 4, 1, 1),
    _CwrTlValueIndex_Type()
)
cwrTlValueIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrTlValueIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlValueIndex.setDescription("This object, along with ifIndex and cwrTlIndex, is the index into the timeline data table.")


class _CwrTlValue_Type(Integer32):
    """Custom type cwrTlValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CwrTlValue_Type.__name__ = "Integer32"
_CwrTlValue_Object = MibTableColumn
cwrTlValue = _CwrTlValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 8, 4, 1, 2),
    _CwrTlValue_Type()
)
cwrTlValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrTlValue.setStatus("current")
if mibBuilder.loadTexts:
    cwrTlValue.setDescription("This object represents the radio signal data sampled.")
_CwrRadioSnapshotGroup_ObjectIdentity = ObjectIdentity
cwrRadioSnapshotGroup = _CwrRadioSnapshotGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9)
)
_CwrSnapshotCtrlTable_Object = MibTable
cwrSnapshotCtrlTable = _CwrSnapshotCtrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 1)
)
if mibBuilder.loadTexts:
    cwrSnapshotCtrlTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapshotCtrlTable.setDescription("This table contains information about the snapshots configured in hardware. When data is collected it will be stored in cwrSnapDataTable.")
_CwrSnapshotCtrlEntry_Object = MibTableRow
cwrSnapshotCtrlEntry = _CwrSnapshotCtrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 1, 1)
)
cwrSnapshotCtrlEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrSnapshotDspNum"),
)
if mibBuilder.loadTexts:
    cwrSnapshotCtrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapshotCtrlEntry.setDescription("This represents one entry in the cwrSnapshotCtrlTable It is indexed by the ifIndex and cwrSnapshotDspNum.")


class _CwrSnapshotDspNum_Type(Integer32):
    """Custom type cwrSnapshotDspNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_CwrSnapshotDspNum_Type.__name__ = "Integer32"
_CwrSnapshotDspNum_Object = MibTableColumn
cwrSnapshotDspNum = _CwrSnapshotDspNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 1, 1, 1),
    _CwrSnapshotDspNum_Type()
)
cwrSnapshotDspNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrSnapshotDspNum.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapshotDspNum.setDescription("This object represents the DSP at which the snapshot needs to be collected.")


class _CwrSnapshotType_Type(Integer32):
    """Custom type cwrSnapshotType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrSnapshotType_Type.__name__ = "Integer32"
_CwrSnapshotType_Object = MibTableColumn
cwrSnapshotType = _CwrSnapshotType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 1, 1, 2),
    _CwrSnapshotType_Type()
)
cwrSnapshotType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrSnapshotType.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapshotType.setDescription("This object represents the attribute that is being snapshoted by the hardware. When a snapshot request is issued up to 4 simultaneous radio signal attribute may be captured at once. The 4 attributes are specified by bit OR'ing the snapshot types identified below. When a snapshot specification is started all the specified attributes are captured simultaneously. The TX and RX types cannot be mixed. RX, Sync types can be mixed. When a snapshot request is issued up to four radio signal attributes may be requested at once, one from each set: =============================================== Type Set1 Set2 =============================================== RX y1n(x1) y2n(x2) H2k(x80) H1k(x40) - - Sync - FreqCorr(x8000) - FLL_FFT_Sp(x20000) TX CodecIn(x200) IFFTIn(x400) =============================================== =============================================== Type Set3 Set4 =============================================== RX Y2k(x8) Y1k(x4) h1n(x10) h2n(x20) zhat(x100) - Sync FreqOffCF(x2000)(*) BrstTimeCF(x1000)(*) - TT_FCorr(x10000) TX - RoundOut(x800) =============================================== (*) BrstTimeCF cannot be mixed with Set2 (*) FreqOffCF cannot be mixed with Set1 Note that only the Tx* attributes may be captured on DSP's 1, 2. The attributes are: RxRawBurstAnt1Y1n(0x01): This represents a snapshot of the received signal for RF resource 1. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. RxRawBurstAnt2Y2n(0x02): This represents a snapshot of the received signal for RF resource 2. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. RxSpectrumAnt1Y1k(0x04): This represents a snapshot of the spectrum of the received signal for RF resource 1. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. RxSpectrumAnt2Y2k(0x08): This represents a snapshot of the spectrum of the received signal for RF resource 2. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. RxTimeDomainChannelAnt1H1n(0x10): This represents a snapshot of the time domain channel for RF resource 1. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. RxTimeDomainChannelAnt2H2n(0x20): This represents a snapshot of the time domain channel for RF resource 2. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. RxFreqDomainChannelAnt1H1k(0x40): This represents a snapshot of the frequency domain channel for RF resource 1. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. RxFreqDomainChannelAnt2H2k(0x80), This represents a snapshot of the frequency domain channel for RF resource 2. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. RxConstellationZHatk(0x100): This represents a snapshot of the soft decisions. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. TxCodecInput(0x200): This represents a snapshot of input values to the Tx Code. Units: Real values. Value: 32 bit quantities. TxIFFTInput(0x400): This represents a snapshot of the IFFT signal for the Transmitted data. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. TxRoundOutput(0x800): This represents a snapshot of the Rounded Constellation signal for the Transmitted data. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. SyncBurstTimeCostFunc(0x1000): This represents the timing cost function for Sync bursts. Units: Real values. Value: 32 bit quantities. SynFreqOffsetCostFunc(0x2000): This represents a snapshot of the frequeny offsets. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. SyncFllFreqCorrelation(0x8000): This represents a snapshot of Frequency correlation. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. SyncFllTrainToneCorrelation(0x10000): This represents a snapshot of Frequency locked loop's Training tone correlation. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities. SyncFllFFTSpectrum(0x20000): This represents a snapshot of Frequency locked loop, FFT Spectrum. For every sample the real and imaginary components are captured. Units: (I, q) Value: 32 bit quantities.")
_CwrSnapshotAction_Type = CwrCollectionAction
_CwrSnapshotAction_Object = MibTableColumn
cwrSnapshotAction = _CwrSnapshotAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 1, 1, 3),
    _CwrSnapshotAction_Type()
)
cwrSnapshotAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrSnapshotAction.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapshotAction.setDescription("This object represents the action to be carried out on this snapshot specification. If a snapshot has been successfully captured then it must be cleared before an other capture may be initiated.")
_CwrSnapshotStatus_Type = CwrCollectionStatus
_CwrSnapshotStatus_Object = MibTableColumn
cwrSnapshotStatus = _CwrSnapshotStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 1, 1, 4),
    _CwrSnapshotStatus_Type()
)
cwrSnapshotStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSnapshotStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapshotStatus.setDescription("This object represents the current status of this snapshot specification. When the status in statusInProgress none of the snapshot parameters can be configured. When the status is statusCaptured then data is available for use.")
_CwrSnapshotRowStatus_Type = RowStatus
_CwrSnapshotRowStatus_Object = MibTableColumn
cwrSnapshotRowStatus = _CwrSnapshotRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 1, 1, 5),
    _CwrSnapshotRowStatus_Type()
)
cwrSnapshotRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cwrSnapshotRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapshotRowStatus.setDescription("This object may be used to create or delete this snapshot specification.")
_CwrSnapSummaryTable_Object = MibTable
cwrSnapSummaryTable = _CwrSnapSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2)
)
if mibBuilder.loadTexts:
    cwrSnapSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapSummaryTable.setDescription("This table contains summary information for captured snapshots defined in cwrSnapshotCtrlTable.")
_CwrSnapSummaryEntry_Object = MibTableRow
cwrSnapSummaryEntry = _CwrSnapSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2, 1)
)
cwrSnapSummaryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrSnapshotDspNum"),
)
if mibBuilder.loadTexts:
    cwrSnapSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapSummaryEntry.setDescription("This represents one entry in the cwrSnapSummaryTable. It is indexed by the ifIndex and cwrSnapDspNum.")


class _CwrSnapAttr1Id_Type(Integer32):
    """Custom type cwrSnapAttr1Id based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrSnapAttr1Id_Type.__name__ = "Integer32"
_CwrSnapAttr1Id_Object = MibTableColumn
cwrSnapAttr1Id = _CwrSnapAttr1Id_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2, 1, 2),
    _CwrSnapAttr1Id_Type()
)
cwrSnapAttr1Id.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSnapAttr1Id.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapAttr1Id.setDescription("This object represents the first snapshot attribute value.")


class _CwrSnapAttr1Size_Type(Integer32):
    """Custom type cwrSnapAttr1Size based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_CwrSnapAttr1Size_Type.__name__ = "Integer32"
_CwrSnapAttr1Size_Object = MibTableColumn
cwrSnapAttr1Size = _CwrSnapAttr1Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2, 1, 3),
    _CwrSnapAttr1Size_Type()
)
cwrSnapAttr1Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSnapAttr1Size.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapAttr1Size.setDescription("This object represents the number of values captured for the snapshot cwrSnapAttr1Id.")


class _CwrSnapAttr2Id_Type(Integer32):
    """Custom type cwrSnapAttr2Id based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrSnapAttr2Id_Type.__name__ = "Integer32"
_CwrSnapAttr2Id_Object = MibTableColumn
cwrSnapAttr2Id = _CwrSnapAttr2Id_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2, 1, 4),
    _CwrSnapAttr2Id_Type()
)
cwrSnapAttr2Id.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSnapAttr2Id.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapAttr2Id.setDescription("This object represents the second snapshot attribute value.")


class _CwrSnapAttr2Size_Type(Integer32):
    """Custom type cwrSnapAttr2Size based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_CwrSnapAttr2Size_Type.__name__ = "Integer32"
_CwrSnapAttr2Size_Object = MibTableColumn
cwrSnapAttr2Size = _CwrSnapAttr2Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2, 1, 5),
    _CwrSnapAttr2Size_Type()
)
cwrSnapAttr2Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSnapAttr2Size.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapAttr2Size.setDescription("This object represents the number of values captured for the snapshot cwrSnapAttr2Id.")


class _CwrSnapAttr3Id_Type(Integer32):
    """Custom type cwrSnapAttr3Id based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrSnapAttr3Id_Type.__name__ = "Integer32"
_CwrSnapAttr3Id_Object = MibTableColumn
cwrSnapAttr3Id = _CwrSnapAttr3Id_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2, 1, 6),
    _CwrSnapAttr3Id_Type()
)
cwrSnapAttr3Id.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSnapAttr3Id.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapAttr3Id.setDescription("This object represents the third snapshot attribute value.")


class _CwrSnapAttr3Size_Type(Integer32):
    """Custom type cwrSnapAttr3Size based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_CwrSnapAttr3Size_Type.__name__ = "Integer32"
_CwrSnapAttr3Size_Object = MibTableColumn
cwrSnapAttr3Size = _CwrSnapAttr3Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2, 1, 7),
    _CwrSnapAttr3Size_Type()
)
cwrSnapAttr3Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSnapAttr3Size.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapAttr3Size.setDescription("This object represents the number of values captured for the snapshot cwrSnapAttr3Id.")


class _CwrSnapAttr4Id_Type(Integer32):
    """Custom type cwrSnapAttr4Id based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CwrSnapAttr4Id_Type.__name__ = "Integer32"
_CwrSnapAttr4Id_Object = MibTableColumn
cwrSnapAttr4Id = _CwrSnapAttr4Id_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2, 1, 8),
    _CwrSnapAttr4Id_Type()
)
cwrSnapAttr4Id.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSnapAttr4Id.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapAttr4Id.setDescription("This object represents the third snapshot attribute value.")


class _CwrSnapAttr4Size_Type(Integer32):
    """Custom type cwrSnapAttr4Size based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_CwrSnapAttr4Size_Type.__name__ = "Integer32"
_CwrSnapAttr4Size_Object = MibTableColumn
cwrSnapAttr4Size = _CwrSnapAttr4Size_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 2, 1, 9),
    _CwrSnapAttr4Size_Type()
)
cwrSnapAttr4Size.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrSnapAttr4Size.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapAttr4Size.setDescription("This object represents the number of values captured for the snapshot cwrSnapAttr4Id.")
_CwrSnapDataTable_Object = MibTable
cwrSnapDataTable = _CwrSnapDataTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 3)
)
if mibBuilder.loadTexts:
    cwrSnapDataTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapDataTable.setDescription("This table contains snapshot values collected based on the specifications in the cwrSnapshotCtrlTable.")
_CwrSnapDataEntry_Object = MibTableRow
cwrSnapDataEntry = _CwrSnapDataEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 3, 1)
)
cwrSnapDataEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrSnapshotDspNum"),
    (0, "CISCO-WIRELESS-IF-MIB", "cwrSnapValueIndex"),
)
if mibBuilder.loadTexts:
    cwrSnapDataEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapDataEntry.setDescription("This represents one entry in the cwrSnapDataTable. It is indexed by the ifIndex and cwrSnapValueIndex. The values in this table represent real numbers or complex numbers. If they are real numbers then cwrRealPart contains the data and cwrImaginaryPart is zero.")


class _CwrSnapValueIndex_Type(Integer32):
    """Custom type cwrSnapValueIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4096),
    )


_CwrSnapValueIndex_Type.__name__ = "Integer32"
_CwrSnapValueIndex_Object = MibTableColumn
cwrSnapValueIndex = _CwrSnapValueIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 3, 1, 1),
    _CwrSnapValueIndex_Type()
)
cwrSnapValueIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrSnapValueIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrSnapValueIndex.setDescription("This object represents the snapshot entry index number.")


class _CwrRealPart_Type(Integer32):
    """Custom type cwrRealPart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CwrRealPart_Type.__name__ = "Integer32"
_CwrRealPart_Object = MibTableColumn
cwrRealPart = _CwrRealPart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 3, 1, 2),
    _CwrRealPart_Type()
)
cwrRealPart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrRealPart.setStatus("current")
if mibBuilder.loadTexts:
    cwrRealPart.setDescription("The data sample value. Real part.")


class _CwrImaginaryPart_Type(Integer32):
    """Custom type cwrImaginaryPart based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-2147483648, 2147483647),
    )


_CwrImaginaryPart_Type.__name__ = "Integer32"
_CwrImaginaryPart_Object = MibTableColumn
cwrImaginaryPart = _CwrImaginaryPart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 9, 3, 1, 3),
    _CwrImaginaryPart_Type()
)
cwrImaginaryPart.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrImaginaryPart.setStatus("current")
if mibBuilder.loadTexts:
    cwrImaginaryPart.setDescription("The data sample value. Imaginary part if the attribute is represented by a complex number.")
_CwrRadioAntennaGroup_ObjectIdentity = ObjectIdentity
cwrRadioAntennaGroup = _CwrRadioAntennaGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10)
)
_CwrAntennaTable_Object = MibTable
cwrAntennaTable = _CwrAntennaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10, 1)
)
if mibBuilder.loadTexts:
    cwrAntennaTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntennaTable.setDescription("This table contains information about the antenns available for use.")
_CwrAntennaEntry_Object = MibTableRow
cwrAntennaEntry = _CwrAntennaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10, 1, 1)
)
cwrAntennaEntry.setIndexNames(
    (0, "CISCO-WIRELESS-IF-MIB", "cwrAntennaIndex"),
)
if mibBuilder.loadTexts:
    cwrAntennaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntennaEntry.setDescription("This represents one entry in the cwrAntennaTable. This table provides details on the antennas available for use on the local system. It is indexed by cwrAntennaIndex.")


class _CwrAntennaIndex_Type(Integer32):
    """Custom type cwrAntennaIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 16),
    )


_CwrAntennaIndex_Type.__name__ = "Integer32"
_CwrAntennaIndex_Object = MibTableColumn
cwrAntennaIndex = _CwrAntennaIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10, 1, 1, 1),
    _CwrAntennaIndex_Type()
)
cwrAntennaIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwrAntennaIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntennaIndex.setDescription("This object represents the index of this entry in the cwrAntennaTable.")


class _CwrAntennaXDim_Type(Integer32):
    """Custom type cwrAntennaXDim based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CwrAntennaXDim_Type.__name__ = "Integer32"
_CwrAntennaXDim_Object = MibTableColumn
cwrAntennaXDim = _CwrAntennaXDim_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10, 1, 1, 2),
    _CwrAntennaXDim_Type()
)
cwrAntennaXDim.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrAntennaXDim.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntennaXDim.setUnits("Inches")
if mibBuilder.loadTexts:
    cwrAntennaXDim.setDescription("This object represents the dimension of the antenna in the X direction.")


class _CwrAntennaYDim_Type(Integer32):
    """Custom type cwrAntennaYDim based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 96),
    )


_CwrAntennaYDim_Type.__name__ = "Integer32"
_CwrAntennaYDim_Object = MibTableColumn
cwrAntennaYDim = _CwrAntennaYDim_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10, 1, 1, 3),
    _CwrAntennaYDim_Type()
)
cwrAntennaYDim.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrAntennaYDim.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntennaYDim.setUnits("Inches")
if mibBuilder.loadTexts:
    cwrAntennaYDim.setDescription("This object represents the dimension of the antenna in the Y direction.")


class _CwrAntennaType_Type(DisplayString):
    """Custom type cwrAntennaType based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CwrAntennaType_Type.__name__ = "DisplayString"
_CwrAntennaType_Object = MibTableColumn
cwrAntennaType = _CwrAntennaType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10, 1, 1, 4),
    _CwrAntennaType_Type()
)
cwrAntennaType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrAntennaType.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntennaType.setDescription("This object represents antenna type for example 'dish-antenna'.")


class _CwrAntennaDescr_Type(DisplayString):
    """Custom type cwrAntennaDescr based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CwrAntennaDescr_Type.__name__ = "DisplayString"
_CwrAntennaDescr_Object = MibTableColumn
cwrAntennaDescr = _CwrAntennaDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10, 1, 1, 5),
    _CwrAntennaDescr_Type()
)
cwrAntennaDescr.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrAntennaDescr.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntennaDescr.setDescription("This object describes the antenna.")


class _CwrAntennaGain_Type(Integer32):
    """Custom type cwrAntennaGain based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60),
    )


_CwrAntennaGain_Type.__name__ = "Integer32"
_CwrAntennaGain_Object = MibTableColumn
cwrAntennaGain = _CwrAntennaGain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10, 1, 1, 6),
    _CwrAntennaGain_Type()
)
cwrAntennaGain.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrAntennaGain.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntennaGain.setUnits("dBi : decibel Isotropic")
if mibBuilder.loadTexts:
    cwrAntennaGain.setDescription("This object represents the gain of this antenna.")


class _CwrAntennaPolarization_Type(Integer32):
    """Custom type cwrAntennaPolarization based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("vertical", 1),
          ("horizontal", 2))
    )


_CwrAntennaPolarization_Type.__name__ = "Integer32"
_CwrAntennaPolarization_Object = MibTableColumn
cwrAntennaPolarization = _CwrAntennaPolarization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 1, 10, 1, 1, 7),
    _CwrAntennaPolarization_Type()
)
cwrAntennaPolarization.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwrAntennaPolarization.setStatus("current")
if mibBuilder.loadTexts:
    cwrAntennaPolarization.setDescription("This object represents the electrirc polarization of the antanna.")
_CwrRadioNotification_ObjectIdentity = ObjectIdentity
cwrRadioNotification = _CwrRadioNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2)
)
_CwrRadioLatestTrap_ObjectIdentity = ObjectIdentity
cwrRadioLatestTrap = _CwrRadioLatestTrap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 1)
)
_CwrRadioTrapTable_Object = MibTable
cwrRadioTrapTable = _CwrRadioTrapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cwrRadioTrapTable.setStatus("current")
if mibBuilder.loadTexts:
    cwrRadioTrapTable.setDescription("This table provides information about the last trap that was generated on this interface.")
_CwrRadioTrapEntry_Object = MibTableRow
cwrRadioTrapEntry = _CwrRadioTrapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 1, 1, 1)
)
cwrRadioTrapEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cwrRadioTrapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwrRadioTrapEntry.setDescription("This represents one entry in this table.")


class _CwrTrapReason_Type(DisplayString):
    """Custom type cwrTrapReason based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CwrTrapReason_Type.__name__ = "DisplayString"
_CwrTrapReason_Object = MibTableColumn
cwrTrapReason = _CwrTrapReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 1, 1, 1, 1),
    _CwrTrapReason_Type()
)
cwrTrapReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwrTrapReason.setStatus("current")
if mibBuilder.loadTexts:
    cwrTrapReason.setDescription("The explanation string for the event trap cwrEventId.")
_CwrRadioDevTraps_ObjectIdentity = ObjectIdentity
cwrRadioDevTraps = _CwrRadioDevTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2)
)
_CwrRadioThreshTraps_ObjectIdentity = ObjectIdentity
cwrRadioThreshTraps = _CwrRadioThreshTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 3)
)
_CwrRadioIfConformance_ObjectIdentity = ObjectIdentity
cwrRadioIfConformance = _CwrRadioIfConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3)
)
_CwrRadioIfCompliances_ObjectIdentity = ObjectIdentity
cwrRadioIfCompliances = _CwrRadioIfCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 1)
)
_CwrRadioIfGroups_ObjectIdentity = ObjectIdentity
cwrRadioIfGroups = _CwrRadioIfGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2)
)

# Managed Objects groups

cwrComplianceRadioGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 1)
)
cwrComplianceRadioGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrRadioNextIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrAcquisitionMode"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSelfTest"),
        ("CISCO-WIRELESS-IF-MIB", "cwrBasePrivacySupport"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTxRfIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRx1RfIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRx2RfIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrClockRefExt"),
        ("CISCO-WIRELESS-IF-MIB", "cwrAntAlignment"),
        ("CISCO-WIRELESS-IF-MIB", "cwrNumRxAntenna"),
        ("CISCO-WIRELESS-IF-MIB", "cwrBandwidth"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThroughput"),
        ("CISCO-WIRELESS-IF-MIB", "cwrOperatingBand"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTxFrequency"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRxFrequency"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTxPower"),
        ("CISCO-WIRELESS-IF-MIB", "cwrCableLoss"),
        ("CISCO-WIRELESS-IF-MIB", "cwrOpStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrCableLossDiversity"),
        ("CISCO-WIRELESS-IF-MIB", "cwrBurstSize"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioGroup.setDescription("Group of objects implemented to configure a point to point wireless radio. This includes the cwrBurstSize object.")

cwrComplianceRadioPhyQualityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 2)
)
cwrComplianceRadioPhyQualityGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrArqPctBw"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArqVoiceLatency"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArqDataLatency"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArqBurstSize"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArqTypicalBitRate"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArqMinBitRate"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArqMaxLatencyJitter"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArqReset"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArqOn"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapReason"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioPhyQualityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioPhyQualityGroup.setDescription("Group of objects implemented to tune phy quality in the point to point wireless systems.")

cwrComplianceRadioRfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 3)
)
cwrComplianceRadioRfGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrRfResIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRFOpMode"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTxFreqRangeMin"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTxFreqRangeMax"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRxFreqRangeMin"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRxFreqRangeMax"),
        ("CISCO-WIRELESS-IF-MIB", "cwrMinTxPower"),
        ("CISCO-WIRELESS-IF-MIB", "cwrMaxTxPower"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfTxOscState"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfAntIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfRxOscState"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfTemperature"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfSupplyVoltageState"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfControlChannelStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrBurstSizeGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrIfTxOscState"),
        ("CISCO-WIRELESS-IF-MIB", "cwrIfRxOscState"),
        ("CISCO-WIRELESS-IF-MIB", "cwrIfRefOscState"),
        ("CISCO-WIRELESS-IF-MIB", "cwrIfResIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrIfInpFreq"),
        ("CISCO-WIRELESS-IF-MIB", "cwrIfOutFreq"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioRfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioRfGroup.setDescription("Group of objects implemented to tune phy quality in the point to point wireless systems. This group includes cwrBurstSizeGroup.")

cwrComplianceReqLinkMetrics = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 4)
)
cwrComplianceReqLinkMetrics.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrLinkCwESThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLinkLowCwDSThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLinkHighCwDSThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLinkCSESThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLink1HrESAlarmThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLink1HrSESAlarmThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLink1HrCSESAlarmThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLink1HrDCMAlarmThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLink24HrESAlarmThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLink24HrSESAlarmThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLink24HrCSESAlarmThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLink24HrDCMAlarmThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrAvailableSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwrUnAvailableSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSyncLossSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwrPctErrorFreeSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwrPctErroredSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwrPctSeverelyErroredSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwrPctAvailSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwrPctCwDegradedMinutes"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSyncSuccessCount"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSyncFailureCount"),
        ("CISCO-WIRELESS-IF-MIB", "cwrManagedSyncLoss"),
        ("CISCO-WIRELESS-IF-MIB", "cwrAutomaticSyncLoss"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLastSyncSuccessTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwrLastSyncFailTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwrEffectivePhyDataRate"),
        ("CISCO-WIRELESS-IF-MIB", "cwrPctEffectivePhyDataRate"),
        ("CISCO-WIRELESS-IF-MIB", "cwr24HrUpdateTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwr24HrErrorFreeSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr24HrErroredSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr24HrSevErroredSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr24HrConsecSvErrSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr24HrDegradedMinutes"),
        ("CISCO-WIRELESS-IF-MIB", "cwr24HrTotalErroredCodewords"),
        ("CISCO-WIRELESS-IF-MIB", "cwr24HrTotalCodewords"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1HrUpdateTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1HrErrorFreeSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1HrErroredSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1HrSevErroredSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1HrConsecSvErrSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1HrDegradedMinutes"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1HrErroredCodewords"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1HrTotalCodewords"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1MinUpdateTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1MinErrorFreeSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1MinErroredSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1MinSevErroredSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1MinConsecSvCwErrSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1MinDegradedSeconds"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1MinErroredCodewords"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1MinCodewords"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecUpdateTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecRxCodewords"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecRSCodewordErrors"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecArqCodewordErrors"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecRxRrCount"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecRxRrEventCount"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecTxArqCount"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecTxArqEventCount"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecCorrectedSyncByteErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecConsecutiveCwErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwr1SecPostARQGoodCodewords"))
)
if mibBuilder.loadTexts:
    cwrComplianceReqLinkMetrics.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceReqLinkMetrics.setDescription("Required Radio link metrics objects for the point to point wireless systems.")

cwrComplianceRadioTestGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 5)
)
cwrComplianceRadioTestGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrLocalLoopbackPoint"),
        ("CISCO-WIRELESS-IF-MIB", "cwrScopePortOn"),
        ("CISCO-WIRELESS-IF-MIB", "cwrScopePortDsp"),
        ("CISCO-WIRELESS-IF-MIB", "cwrScopePortAttribute"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioTestGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioTestGroup.setDescription("Group of objects implemented in the point to point wireless system for Testing the link.")

cwrComplianceHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 6)
)
cwrComplianceHistoryGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrHistClass"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfResourceId"),
        ("CISCO-WIRELESS-IF-MIB", "cwrDspNumber"),
        ("CISCO-WIRELESS-IF-MIB", "cwrStartBinValue"),
        ("CISCO-WIRELESS-IF-MIB", "cwrBinDelta"),
        ("CISCO-WIRELESS-IF-MIB", "cwrNumHistBins"),
        ("CISCO-WIRELESS-IF-MIB", "cwrUpdateRate"),
        ("CISCO-WIRELESS-IF-MIB", "cwrCollDuration"),
        ("CISCO-WIRELESS-IF-MIB", "cwrOwnerId"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistBitShift"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistToneSelection"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistToneValue"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistAction"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistRowStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistPeriodicSum"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistUpdateTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistMin"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistMax"),
        ("CISCO-WIRELESS-IF-MIB", "cwrHistMean"),
        ("CISCO-WIRELESS-IF-MIB", "cwrValue"))
)
if mibBuilder.loadTexts:
    cwrComplianceHistoryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceHistoryGroup.setDescription("Group of objects implemented in the point to point wireless system for capturing histograms of radio signal parameters on the radio interface.")

cwrComplianceRadioTlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 7)
)
cwrComplianceRadioTlGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrThreshAttribute"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThreshType"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThreshAntId"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThreshValue"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThreshHysteresisTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThreshLimitTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThreshRowStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThreshDspNum"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlClass"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlRfResourceId"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlDspNum"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlNumDataValues"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlDecimationFactor"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlPreSumShift"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlToneSelection"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlToneValue"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlThreshIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlAction"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlPostTrigBufMgmt"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlRowStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlUpdateTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlNumValues"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlTriggerLoc"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTlValue"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioTlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioTlGroup.setDescription("Group of objects implemented in the point to point wireless system for establishing thresholds and capturing timeline data.")

cwrComplianceRadioSnapshotGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 8)
)
cwrComplianceRadioSnapshotGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrSnapshotType"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapshotAction"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapshotStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapshotRowStatus"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapAttr1Id"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapAttr1Size"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapAttr2Id"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapAttr2Size"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapAttr3Id"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapAttr3Size"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapAttr4Id"),
        ("CISCO-WIRELESS-IF-MIB", "cwrSnapAttr4Size"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRealPart"),
        ("CISCO-WIRELESS-IF-MIB", "cwrImaginaryPart"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioSnapshotGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioSnapshotGroup.setDescription("Group of objects implemented in the point to point wireless system for capturing snapshots of various parameters on the radio interface.")

cwrComplianceRadioAntennaGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 9)
)
cwrComplianceRadioAntennaGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrAntennaXDim"),
        ("CISCO-WIRELESS-IF-MIB", "cwrAntennaYDim"),
        ("CISCO-WIRELESS-IF-MIB", "cwrAntennaType"),
        ("CISCO-WIRELESS-IF-MIB", "cwrAntennaDescr"),
        ("CISCO-WIRELESS-IF-MIB", "cwrAntennaGain"),
        ("CISCO-WIRELESS-IF-MIB", "cwrAntennaPolarization"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioAntennaGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioAntennaGroup.setDescription("Group of objects implemented in the point to point wireless system for managing the antennas available in the system.")

cwrComplianceRadioPhyByteErrGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 10)
)
cwrComplianceRadioPhyByteErrGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrArq1ByteErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArq2ByteErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArq3ByteErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArq4ByteErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArq5ByteErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArq6ByteErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArq7ByteErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArq8ByteErrs"),
        ("CISCO-WIRELESS-IF-MIB", "cwrArq9ByteErrs"))
)
if mibBuilder.loadTexts:
    cwrComplianceRadioPhyByteErrGroup.setStatus("current")
if mibBuilder.loadTexts:
    cwrComplianceRadioPhyByteErrGroup.setDescription("Group of objects implemented in the point to point wireless system for tracking the number of errored bytes that were automatically corrected.")


# Notification objects

cwrTrapConfigMismatch = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 1)
)
cwrTrapConfigMismatch.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapReason"))
)
if mibBuilder.loadTexts:
    cwrTrapConfigMismatch.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapConfigMismatch.setDescription("The radio subsystem has detected that the combination of the configuration parameters that has been requested is inconsistent and cannot be supported. The cwrTrapReason is the textual description of what parameter causes the mismatch.")

cwrTrapInitFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 2)
)
cwrTrapInitFailure.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapReason"))
)
if mibBuilder.loadTexts:
    cwrTrapInitFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapInitFailure.setDescription("The radio subsystem has failed to initialize the hardware successfully. This implies that there is a critical error condition in the associated hardware. The cwrTrapReason specifies the reason the init failed.")

cwrTrapLinkQuality = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 3)
)
cwrTrapLinkQuality.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapReason"))
)
if mibBuilder.loadTexts:
    cwrTrapLinkQuality.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapLinkQuality.setDescription("The radio subsystem has detected a significant change in the radio link quality. The cwrTrapReason will describe the quality.")

cwrTrapLinkSyncLost = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 4)
)
cwrTrapLinkSyncLost.setObjects(
    ("IF-MIB", "ifIndex")
)
if mibBuilder.loadTexts:
    cwrTrapLinkSyncLost.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapLinkSyncLost.setDescription("The radio link has lost synchronization with the remote end.")

cwrTrapLinkSyncAcquired = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 5)
)
cwrTrapLinkSyncAcquired.setObjects(
    ("IF-MIB", "ifIndex")
)
if mibBuilder.loadTexts:
    cwrTrapLinkSyncAcquired.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapLinkSyncAcquired.setDescription("The radio link has acquired synchronization with the remote end.")

cwrTrapIfRxOsc = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 6)
)
cwrTrapIfRxOsc.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrIfRxOscState"))
)
if mibBuilder.loadTexts:
    cwrTrapIfRxOsc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapIfRxOsc.setDescription("The IF receive frequency oscillator has changed state.")

cwrTrapIfTxOsc = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 7)
)
cwrTrapIfTxOsc.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrIfTxOscState"))
)
if mibBuilder.loadTexts:
    cwrTrapIfTxOsc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapIfTxOsc.setDescription("The IF transmit frequency oscillator has changed state.")

cwrTrapIfRefOsc = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 8)
)
cwrTrapIfRefOsc.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrIfRefOscState"))
)
if mibBuilder.loadTexts:
    cwrTrapIfRefOsc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapIfRefOsc.setDescription("The IF Reference Frequency oscillator has changed state.")

cwrTrapRfSupplyVoltage = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 9)
)
cwrTrapRfSupplyVoltage.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfSupplyVoltageState"))
)
if mibBuilder.loadTexts:
    cwrTrapRfSupplyVoltage.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapRfSupplyVoltage.setDescription("The supply voltage to the RF resource has changed. The cwrRfSupplyVoltageState specifies whether the supply voltage is in spec or not.")

cwrTrapRfRxOsc = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 10)
)
cwrTrapRfRxOsc.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfRxOscState"))
)
if mibBuilder.loadTexts:
    cwrTrapRfRxOsc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapRfRxOsc.setDescription("The RF receive frequency oscillator has changed state. The cwrRfIndex identifies the RF resource that is the cause of this trap. The cwrRfRxOscState specifies the state of the oscilator.")

cwrTrapRfTxOsc = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 11)
)
cwrTrapRfTxOsc.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfTxOscState"))
)
if mibBuilder.loadTexts:
    cwrTrapRfTxOsc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapRfTxOsc.setDescription("The RF transmit frequency oscillator has changed state. The cwrRfIndex identifies the RF resource that is the cause of this trap. The cwrRfRxOscState specifies the state of the oscilator.")

cwrTrapRfTemp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 12)
)
cwrTrapRfTemp.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfTemperature"))
)
if mibBuilder.loadTexts:
    cwrTrapRfTemp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapRfTemp.setDescription("The temperature of the RF module identified by cwrRfIndex has exceeded a defined reference.")

cwrTrapRfStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 13)
)
cwrTrapRfStatusChange.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrRfStatus"))
)
if mibBuilder.loadTexts:
    cwrTrapRfStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapRfStatusChange.setDescription("This trap indicates that the RF resource either came online(1) or went offline(2). The cwrRfIndex will identify which resource changed state and cwrRfStatus will identify what state it is in.")

cwrTrapLink1HrThresh = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 14)
)
cwrTrapLink1HrThresh.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapReason"))
)
if mibBuilder.loadTexts:
    cwrTrapLink1HrThresh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapLink1HrThresh.setDescription("One of cwrLink1HrESAlarmThresh, cwrLink1HrSESAlarmThresh, cwrLink1HrCSESAlarmThresh, cwrLink1HrDCMAlarmThresh was was exceeded. The cwrTrapReason will identify which threshold was exceeded.")

cwrTrapLink24HrThresh = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 2, 15)
)
cwrTrapLink24HrThresh.setObjects(
      *(("IF-MIB", "ifIndex"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapReason"))
)
if mibBuilder.loadTexts:
    cwrTrapLink24HrThresh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapLink24HrThresh.setDescription("One of cwrLink24HrESAlarmThresh, cwrLink24HrSESAlarmThresh, cwrLink24HrCSESAlarmThresh, cwrLink24HrDCMAlarmThresh was was exceeded. The cwrTrapReason will identify which threshold was exceeded.")

cwrTrapThresh = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 2, 3, 1)
)
cwrTrapThresh.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrThreshValue"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThreshHysteresisTime"),
        ("CISCO-WIRELESS-IF-MIB", "cwrThreshLimitTime"))
)
if mibBuilder.loadTexts:
    cwrTrapThresh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrTrapThresh.setDescription("The radio subsystem generates this trap when a threshold crosses its specified limit. The parameters identify the following cwrThreshValue - The value that was crossed. cwrThreshHysteresisTime - The Hysteresis time that was specified. cwrThreshLimitTime - The Limit time that was specified.")


# Notifications groups

cwrComplianceNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 2, 11)
)
cwrComplianceNotifGroup.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrTrapConfigMismatch"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapInitFailure"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapLinkQuality"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapLinkSyncLost"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapLinkSyncAcquired"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapIfRxOsc"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapIfTxOsc"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapIfRefOsc"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapRfSupplyVoltage"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapRfRxOsc"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapRfTxOsc"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapRfTemp"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapRfStatusChange"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapLink1HrThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapLink24HrThresh"),
        ("CISCO-WIRELESS-IF-MIB", "cwrTrapThresh"))
)
if mibBuilder.loadTexts:
    cwrComplianceNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrComplianceNotifGroup.setDescription("A group of notifications. Note that none of these notifications were originally defined with an OID having 0 as its next-to-last sub-identifier. Therefore, none of these notifications are reverse-mappable between SNMPv1 and SNMPv2/SNMPv3.")


# Agent capabilities


# Module compliance

cwrRadioBasicCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 136, 3, 1, 1)
)
cwrRadioBasicCompliance.setObjects(
      *(("CISCO-WIRELESS-IF-MIB", "cwrComplianceRadioGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceRadioPhyQualityGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceRadioRfGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceReqLinkMetrics"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceRadioTestGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceHistoryGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceRadioTlGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceRadioSnapshotGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceRadioAntennaGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceRadioPhyByteErrGroup"),
        ("CISCO-WIRELESS-IF-MIB", "cwrComplianceNotifGroup"))
)
if mibBuilder.loadTexts:
    cwrRadioBasicCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cwrRadioBasicCompliance.setDescription("The compliance statement for devices that Point to Point wireless interface compliant to Cisco Systems Inc. specification.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WIRELESS-IF-MIB",
    **{"ciscoWirelessIfMIB": ciscoWirelessIfMIB,
       "cwrRadioMibObjects": cwrRadioMibObjects,
       "cwrRadioInternal": cwrRadioInternal,
       "cwrTestGroup": cwrTestGroup,
       "cwrLoopbackTable": cwrLoopbackTable,
       "cwrLoopbackEntry": cwrLoopbackEntry,
       "cwrLocalLoopbackPoint": cwrLocalLoopbackPoint,
       "cwrScopePortTable": cwrScopePortTable,
       "cwrScopePortEntry": cwrScopePortEntry,
       "cwrScopePortOn": cwrScopePortOn,
       "cwrScopePortDsp": cwrScopePortDsp,
       "cwrScopePortAttribute": cwrScopePortAttribute,
       "cwrRadioCommon": cwrRadioCommon,
       "cwrRadioNextIndex": cwrRadioNextIndex,
       "cwrRadioBaseGroup": cwrRadioBaseGroup,
       "cwrRadioBaseTable": cwrRadioBaseTable,
       "cwrRadioBaseEntry": cwrRadioBaseEntry,
       "cwrAcquisitionMode": cwrAcquisitionMode,
       "cwrSelfTest": cwrSelfTest,
       "cwrBasePrivacySupport": cwrBasePrivacySupport,
       "cwrTxRfIndex": cwrTxRfIndex,
       "cwrRx1RfIndex": cwrRx1RfIndex,
       "cwrRx2RfIndex": cwrRx2RfIndex,
       "cwrClockRefExt": cwrClockRefExt,
       "cwrAntAlignment": cwrAntAlignment,
       "cwrRadioPhyTable": cwrRadioPhyTable,
       "cwrRadioPhyEntry": cwrRadioPhyEntry,
       "cwrNumRxAntenna": cwrNumRxAntenna,
       "cwrBandwidth": cwrBandwidth,
       "cwrThroughput": cwrThroughput,
       "cwrOperatingBand": cwrOperatingBand,
       "cwrTxFrequency": cwrTxFrequency,
       "cwrRxFrequency": cwrRxFrequency,
       "cwrTxPower": cwrTxPower,
       "cwrCableLoss": cwrCableLoss,
       "cwrOpStatus": cwrOpStatus,
       "cwrCableLossDiversity": cwrCableLossDiversity,
       "cwrBurstSize": cwrBurstSize,
       "cwrRadioPhyQualityGroup": cwrRadioPhyQualityGroup,
       "cwrPhyQualityTable": cwrPhyQualityTable,
       "cwrPhyQualityEntry": cwrPhyQualityEntry,
       "cwrArqPctBw": cwrArqPctBw,
       "cwrArqVoiceLatency": cwrArqVoiceLatency,
       "cwrArqDataLatency": cwrArqDataLatency,
       "cwrArqBurstSize": cwrArqBurstSize,
       "cwrArqTypicalBitRate": cwrArqTypicalBitRate,
       "cwrArqMinBitRate": cwrArqMinBitRate,
       "cwrArqMaxLatencyJitter": cwrArqMaxLatencyJitter,
       "cwrArqReset": cwrArqReset,
       "cwrArqOn": cwrArqOn,
       "cwrPhyCorrectedBytesTable": cwrPhyCorrectedBytesTable,
       "cwrPhyCorrectedBytesEntry": cwrPhyCorrectedBytesEntry,
       "cwrArq1ByteErrs": cwrArq1ByteErrs,
       "cwrArq2ByteErrs": cwrArq2ByteErrs,
       "cwrArq3ByteErrs": cwrArq3ByteErrs,
       "cwrArq4ByteErrs": cwrArq4ByteErrs,
       "cwrArq5ByteErrs": cwrArq5ByteErrs,
       "cwrArq6ByteErrs": cwrArq6ByteErrs,
       "cwrArq7ByteErrs": cwrArq7ByteErrs,
       "cwrArq8ByteErrs": cwrArq8ByteErrs,
       "cwrArq9ByteErrs": cwrArq9ByteErrs,
       "cwrRadioFreqResGroup": cwrRadioFreqResGroup,
       "cwrRfTable": cwrRfTable,
       "cwrRfEntry": cwrRfEntry,
       "cwrRfIndex": cwrRfIndex,
       "cwrRfResIndex": cwrRfResIndex,
       "cwrRFOpMode": cwrRFOpMode,
       "cwrTxFreqRangeMin": cwrTxFreqRangeMin,
       "cwrTxFreqRangeMax": cwrTxFreqRangeMax,
       "cwrRxFreqRangeMin": cwrRxFreqRangeMin,
       "cwrRxFreqRangeMax": cwrRxFreqRangeMax,
       "cwrMinTxPower": cwrMinTxPower,
       "cwrMaxTxPower": cwrMaxTxPower,
       "cwrRfTxOscState": cwrRfTxOscState,
       "cwrRfAntIndex": cwrRfAntIndex,
       "cwrRfRxOscState": cwrRfRxOscState,
       "cwrRfTemperature": cwrRfTemperature,
       "cwrRfSupplyVoltageState": cwrRfSupplyVoltageState,
       "cwrRfStatus": cwrRfStatus,
       "cwrRfControlChannelStatus": cwrRfControlChannelStatus,
       "cwrBurstSizeGroup": cwrBurstSizeGroup,
       "cwrIntFreqTable": cwrIntFreqTable,
       "cwrIntFreqEntry": cwrIntFreqEntry,
       "cwrIfTxOscState": cwrIfTxOscState,
       "cwrIfRxOscState": cwrIfRxOscState,
       "cwrIfRefOscState": cwrIfRefOscState,
       "cwrIfResIndex": cwrIfResIndex,
       "cwrIfInpFreq": cwrIfInpFreq,
       "cwrIfOutFreq": cwrIfOutFreq,
       "cwrRadioMetricsGroup": cwrRadioMetricsGroup,
       "cwrLinkMetricsThresholdTable": cwrLinkMetricsThresholdTable,
       "cwrLinkMetricsThreshEntry": cwrLinkMetricsThreshEntry,
       "cwrLinkCwESThresh": cwrLinkCwESThresh,
       "cwrLinkLowCwDSThresh": cwrLinkLowCwDSThresh,
       "cwrLinkHighCwDSThresh": cwrLinkHighCwDSThresh,
       "cwrLinkCSESThresh": cwrLinkCSESThresh,
       "cwrLink1HrESAlarmThresh": cwrLink1HrESAlarmThresh,
       "cwrLink1HrSESAlarmThresh": cwrLink1HrSESAlarmThresh,
       "cwrLink1HrCSESAlarmThresh": cwrLink1HrCSESAlarmThresh,
       "cwrLink1HrDCMAlarmThresh": cwrLink1HrDCMAlarmThresh,
       "cwrLink24HrESAlarmThresh": cwrLink24HrESAlarmThresh,
       "cwrLink24HrSESAlarmThresh": cwrLink24HrSESAlarmThresh,
       "cwrLink24HrCSESAlarmThresh": cwrLink24HrCSESAlarmThresh,
       "cwrLink24HrDCMAlarmThresh": cwrLink24HrDCMAlarmThresh,
       "cwrCumulativeMetricsTable": cwrCumulativeMetricsTable,
       "cwrCumulativeMetricsEntry": cwrCumulativeMetricsEntry,
       "cwrAvailableSeconds": cwrAvailableSeconds,
       "cwrUnAvailableSeconds": cwrUnAvailableSeconds,
       "cwrSyncLossSeconds": cwrSyncLossSeconds,
       "cwrPctErrorFreeSeconds": cwrPctErrorFreeSeconds,
       "cwrPctErroredSeconds": cwrPctErroredSeconds,
       "cwrPctSeverelyErroredSeconds": cwrPctSeverelyErroredSeconds,
       "cwrPctAvailSeconds": cwrPctAvailSeconds,
       "cwrPctCwDegradedMinutes": cwrPctCwDegradedMinutes,
       "cwrSyncSuccessCount": cwrSyncSuccessCount,
       "cwrSyncFailureCount": cwrSyncFailureCount,
       "cwrManagedSyncLoss": cwrManagedSyncLoss,
       "cwrAutomaticSyncLoss": cwrAutomaticSyncLoss,
       "cwrLastSyncSuccessTime": cwrLastSyncSuccessTime,
       "cwrLastSyncFailTime": cwrLastSyncFailTime,
       "cwrEffectivePhyDataRate": cwrEffectivePhyDataRate,
       "cwrPctEffectivePhyDataRate": cwrPctEffectivePhyDataRate,
       "cwr24HrMetricsTable": cwr24HrMetricsTable,
       "cwr24HrMetricsEntry": cwr24HrMetricsEntry,
       "cwr24HrMetricsIndex": cwr24HrMetricsIndex,
       "cwr24HrUpdateTime": cwr24HrUpdateTime,
       "cwr24HrErrorFreeSeconds": cwr24HrErrorFreeSeconds,
       "cwr24HrErroredSeconds": cwr24HrErroredSeconds,
       "cwr24HrSevErroredSeconds": cwr24HrSevErroredSeconds,
       "cwr24HrConsecSvErrSeconds": cwr24HrConsecSvErrSeconds,
       "cwr24HrDegradedMinutes": cwr24HrDegradedMinutes,
       "cwr24HrTotalErroredCodewords": cwr24HrTotalErroredCodewords,
       "cwr24HrTotalCodewords": cwr24HrTotalCodewords,
       "cwr1HrMetricsTable": cwr1HrMetricsTable,
       "cwr1HrMetricsEntry": cwr1HrMetricsEntry,
       "cwr1HrMetricsIndex": cwr1HrMetricsIndex,
       "cwr1HrUpdateTime": cwr1HrUpdateTime,
       "cwr1HrErrorFreeSeconds": cwr1HrErrorFreeSeconds,
       "cwr1HrErroredSeconds": cwr1HrErroredSeconds,
       "cwr1HrSevErroredSeconds": cwr1HrSevErroredSeconds,
       "cwr1HrConsecSvErrSeconds": cwr1HrConsecSvErrSeconds,
       "cwr1HrDegradedMinutes": cwr1HrDegradedMinutes,
       "cwr1HrErroredCodewords": cwr1HrErroredCodewords,
       "cwr1HrTotalCodewords": cwr1HrTotalCodewords,
       "cwr1MinMetricsTable": cwr1MinMetricsTable,
       "cwr1MinMetricsEntry": cwr1MinMetricsEntry,
       "cwr1MinMetricsIndex": cwr1MinMetricsIndex,
       "cwr1MinUpdateTime": cwr1MinUpdateTime,
       "cwr1MinErrorFreeSeconds": cwr1MinErrorFreeSeconds,
       "cwr1MinErroredSeconds": cwr1MinErroredSeconds,
       "cwr1MinSevErroredSeconds": cwr1MinSevErroredSeconds,
       "cwr1MinConsecSvCwErrSeconds": cwr1MinConsecSvCwErrSeconds,
       "cwr1MinDegradedSeconds": cwr1MinDegradedSeconds,
       "cwr1MinErroredCodewords": cwr1MinErroredCodewords,
       "cwr1MinCodewords": cwr1MinCodewords,
       "cwr1SecMetricsTable": cwr1SecMetricsTable,
       "cwr1SecMetricsEntry": cwr1SecMetricsEntry,
       "cwr1SecIndex": cwr1SecIndex,
       "cwr1SecUpdateTime": cwr1SecUpdateTime,
       "cwr1SecRxCodewords": cwr1SecRxCodewords,
       "cwr1SecRSCodewordErrors": cwr1SecRSCodewordErrors,
       "cwr1SecArqCodewordErrors": cwr1SecArqCodewordErrors,
       "cwr1SecRxRrCount": cwr1SecRxRrCount,
       "cwr1SecRxRrEventCount": cwr1SecRxRrEventCount,
       "cwr1SecTxArqCount": cwr1SecTxArqCount,
       "cwr1SecTxArqEventCount": cwr1SecTxArqEventCount,
       "cwr1SecCorrectedSyncByteErrs": cwr1SecCorrectedSyncByteErrs,
       "cwr1SecConsecutiveCwErrs": cwr1SecConsecutiveCwErrs,
       "cwr1SecPostARQGoodCodewords": cwr1SecPostARQGoodCodewords,
       "cwrRadioHistoryGroup": cwrRadioHistoryGroup,
       "cwrHistCtrlTable": cwrHistCtrlTable,
       "cwrHistCtrlEntry": cwrHistCtrlEntry,
       "cwrHistIndex": cwrHistIndex,
       "cwrHistClass": cwrHistClass,
       "cwrRfResourceId": cwrRfResourceId,
       "cwrDspNumber": cwrDspNumber,
       "cwrStartBinValue": cwrStartBinValue,
       "cwrBinDelta": cwrBinDelta,
       "cwrNumHistBins": cwrNumHistBins,
       "cwrUpdateRate": cwrUpdateRate,
       "cwrCollDuration": cwrCollDuration,
       "cwrOwnerId": cwrOwnerId,
       "cwrHistBitShift": cwrHistBitShift,
       "cwrHistToneSelection": cwrHistToneSelection,
       "cwrHistToneValue": cwrHistToneValue,
       "cwrHistAction": cwrHistAction,
       "cwrHistStatus": cwrHistStatus,
       "cwrHistRowStatus": cwrHistRowStatus,
       "cwrHistPeriodicSum": cwrHistPeriodicSum,
       "cwrHistSummaryTable": cwrHistSummaryTable,
       "cwrHistSummaryEntry": cwrHistSummaryEntry,
       "cwrHistUpdateTime": cwrHistUpdateTime,
       "cwrHistMin": cwrHistMin,
       "cwrHistMax": cwrHistMax,
       "cwrHistMean": cwrHistMean,
       "cwrHistDataTable": cwrHistDataTable,
       "cwrHistDataEntry": cwrHistDataEntry,
       "cwrHistBinIndex": cwrHistBinIndex,
       "cwrValue": cwrValue,
       "cwrRadioTimelineGroup": cwrRadioTimelineGroup,
       "cwrThresholdTable": cwrThresholdTable,
       "cwrThresholdEntry": cwrThresholdEntry,
       "cwrThreshIndex": cwrThreshIndex,
       "cwrThreshAttribute": cwrThreshAttribute,
       "cwrThreshType": cwrThreshType,
       "cwrThreshAntId": cwrThreshAntId,
       "cwrThreshValue": cwrThreshValue,
       "cwrThreshHysteresisTime": cwrThreshHysteresisTime,
       "cwrThreshLimitTime": cwrThreshLimitTime,
       "cwrThreshDspNum": cwrThreshDspNum,
       "cwrThreshRowStatus": cwrThreshRowStatus,
       "cwrTlCtrlTable": cwrTlCtrlTable,
       "cwrTlCtrlEntry": cwrTlCtrlEntry,
       "cwrTlIndex": cwrTlIndex,
       "cwrTlClass": cwrTlClass,
       "cwrTlRfResourceId": cwrTlRfResourceId,
       "cwrTlDspNum": cwrTlDspNum,
       "cwrTlNumDataValues": cwrTlNumDataValues,
       "cwrTlDecimationFactor": cwrTlDecimationFactor,
       "cwrTlPreSumShift": cwrTlPreSumShift,
       "cwrTlToneSelection": cwrTlToneSelection,
       "cwrTlToneValue": cwrTlToneValue,
       "cwrTlThreshIndex": cwrTlThreshIndex,
       "cwrTlAction": cwrTlAction,
       "cwrTlStatus": cwrTlStatus,
       "cwrTlPostTrigBufMgmt": cwrTlPostTrigBufMgmt,
       "cwrTlRowStatus": cwrTlRowStatus,
       "cwrTlSummaryTable": cwrTlSummaryTable,
       "cwrTlSummaryEntry": cwrTlSummaryEntry,
       "cwrTlUpdateTime": cwrTlUpdateTime,
       "cwrTlNumValues": cwrTlNumValues,
       "cwrTlTriggerLoc": cwrTlTriggerLoc,
       "cwrTlDataTable": cwrTlDataTable,
       "cwrTlDataEntry": cwrTlDataEntry,
       "cwrTlValueIndex": cwrTlValueIndex,
       "cwrTlValue": cwrTlValue,
       "cwrRadioSnapshotGroup": cwrRadioSnapshotGroup,
       "cwrSnapshotCtrlTable": cwrSnapshotCtrlTable,
       "cwrSnapshotCtrlEntry": cwrSnapshotCtrlEntry,
       "cwrSnapshotDspNum": cwrSnapshotDspNum,
       "cwrSnapshotType": cwrSnapshotType,
       "cwrSnapshotAction": cwrSnapshotAction,
       "cwrSnapshotStatus": cwrSnapshotStatus,
       "cwrSnapshotRowStatus": cwrSnapshotRowStatus,
       "cwrSnapSummaryTable": cwrSnapSummaryTable,
       "cwrSnapSummaryEntry": cwrSnapSummaryEntry,
       "cwrSnapAttr1Id": cwrSnapAttr1Id,
       "cwrSnapAttr1Size": cwrSnapAttr1Size,
       "cwrSnapAttr2Id": cwrSnapAttr2Id,
       "cwrSnapAttr2Size": cwrSnapAttr2Size,
       "cwrSnapAttr3Id": cwrSnapAttr3Id,
       "cwrSnapAttr3Size": cwrSnapAttr3Size,
       "cwrSnapAttr4Id": cwrSnapAttr4Id,
       "cwrSnapAttr4Size": cwrSnapAttr4Size,
       "cwrSnapDataTable": cwrSnapDataTable,
       "cwrSnapDataEntry": cwrSnapDataEntry,
       "cwrSnapValueIndex": cwrSnapValueIndex,
       "cwrRealPart": cwrRealPart,
       "cwrImaginaryPart": cwrImaginaryPart,
       "cwrRadioAntennaGroup": cwrRadioAntennaGroup,
       "cwrAntennaTable": cwrAntennaTable,
       "cwrAntennaEntry": cwrAntennaEntry,
       "cwrAntennaIndex": cwrAntennaIndex,
       "cwrAntennaXDim": cwrAntennaXDim,
       "cwrAntennaYDim": cwrAntennaYDim,
       "cwrAntennaType": cwrAntennaType,
       "cwrAntennaDescr": cwrAntennaDescr,
       "cwrAntennaGain": cwrAntennaGain,
       "cwrAntennaPolarization": cwrAntennaPolarization,
       "cwrRadioNotification": cwrRadioNotification,
       "cwrRadioLatestTrap": cwrRadioLatestTrap,
       "cwrRadioTrapTable": cwrRadioTrapTable,
       "cwrRadioTrapEntry": cwrRadioTrapEntry,
       "cwrTrapReason": cwrTrapReason,
       "cwrRadioDevTraps": cwrRadioDevTraps,
       "cwrTrapConfigMismatch": cwrTrapConfigMismatch,
       "cwrTrapInitFailure": cwrTrapInitFailure,
       "cwrTrapLinkQuality": cwrTrapLinkQuality,
       "cwrTrapLinkSyncLost": cwrTrapLinkSyncLost,
       "cwrTrapLinkSyncAcquired": cwrTrapLinkSyncAcquired,
       "cwrTrapIfRxOsc": cwrTrapIfRxOsc,
       "cwrTrapIfTxOsc": cwrTrapIfTxOsc,
       "cwrTrapIfRefOsc": cwrTrapIfRefOsc,
       "cwrTrapRfSupplyVoltage": cwrTrapRfSupplyVoltage,
       "cwrTrapRfRxOsc": cwrTrapRfRxOsc,
       "cwrTrapRfTxOsc": cwrTrapRfTxOsc,
       "cwrTrapRfTemp": cwrTrapRfTemp,
       "cwrTrapRfStatusChange": cwrTrapRfStatusChange,
       "cwrTrapLink1HrThresh": cwrTrapLink1HrThresh,
       "cwrTrapLink24HrThresh": cwrTrapLink24HrThresh,
       "cwrRadioThreshTraps": cwrRadioThreshTraps,
       "cwrTrapThresh": cwrTrapThresh,
       "cwrRadioIfConformance": cwrRadioIfConformance,
       "cwrRadioIfCompliances": cwrRadioIfCompliances,
       "cwrRadioBasicCompliance": cwrRadioBasicCompliance,
       "cwrRadioIfGroups": cwrRadioIfGroups,
       "cwrComplianceRadioGroup": cwrComplianceRadioGroup,
       "cwrComplianceRadioPhyQualityGroup": cwrComplianceRadioPhyQualityGroup,
       "cwrComplianceRadioRfGroup": cwrComplianceRadioRfGroup,
       "cwrComplianceReqLinkMetrics": cwrComplianceReqLinkMetrics,
       "cwrComplianceRadioTestGroup": cwrComplianceRadioTestGroup,
       "cwrComplianceHistoryGroup": cwrComplianceHistoryGroup,
       "cwrComplianceRadioTlGroup": cwrComplianceRadioTlGroup,
       "cwrComplianceRadioSnapshotGroup": cwrComplianceRadioSnapshotGroup,
       "cwrComplianceRadioAntennaGroup": cwrComplianceRadioAntennaGroup,
       "cwrComplianceRadioPhyByteErrGroup": cwrComplianceRadioPhyByteErrGroup,
       "cwrComplianceNotifGroup": cwrComplianceNotifGroup}
)
