# SNMP MIB module (CISCO-DOT11-HT-MAC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DOT11-HT-MAC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:12:55 2026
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

ciscoDot11HtMacMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 626)
)
if mibBuilder.loadTexts:
    ciscoDot11HtMacMIB.setRevisions(
        ("2007-05-16 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDot11HtMacMIB.setLastUpdated("200705160000Z")
if mibBuilder.loadTexts:
    ciscoDot11HtMacMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDot11HtMacMIB.setContactInfo(" Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoDot11HtMacMIB.setDescription("This MIB is intended to be implemented on Cisco's WLAN devices that provide the wired uplink to wireless clients through the high-throughput dot11 radios compliant to the 802.11n specification. The MIB describes the MAC layer parameters of the 802.11n compliant radio interfaces. GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. A-MPDU An aggregated format that consists of several MAC Protocol Data Units being aggregated and transmitted in one PHY Service Data Unit. A-MSDU An aggregated format that consists of several MAC Service Data Units being aggregated and transmitted in one MAC Protocol Data Unit. Block-Ack This refers to the acknowledgement done for all the MPDUs in an A-MDPU. Basic Service Set ( BSS ) The IEEE 802.11 BSS of an AP comprises of the stations directly associating with the AP. Dual CTS Clear-To-Send control frame is sent by the receiver in response to the Request-To-Send (RTS) control frame from the sender to virtually reserve the wireless medium for data transfer. Dual CTS mechanism is used by the AP to reserve the wireless medium for wireless devices that do not support STBC. Green Field A mode of operation where high-throughput 802.11n frames are transmitted without a legacy compatible part. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. Mobile Node and client are used interchangeably. Modulation and Coding Scheme ( MCS ) This is a value that determines the modulation, coding and number of spatial channels. Each scheme specifies the modulation technique, coding rate , number of spatial streams etc and the corresponding data rate. Multiple Input Multiple Output ( MIMO ) This technique advocates sending and receiving data communication signals through multiple antennas. MIMO uses the multiple streams to transmit more information and recombine the signal at the receiving end. This brings more reliability and significant gain over the traditional antenna systems. Power Save Multi-Poll ( PSMP ) A MAC control frame that schedules the transmissions and receptions of PSMP-enabled devices. Phased Coexistence Operation ( PCO ) A BSS mode with alternating 20MHz and 40MHz phases of operation controlled by a PCO AP. Space-Time Block Coding ( STBC ) By this technique, a wireless device transmits several copies of a data stream across a series of antennas so that the receiver can use the various received portions of the data signal to improve reliability of data transfer. Reduced Inter-Frame Space ( RIFS ) A time interval between multiple transmissions of a single transmitter used to reduce overhead and increase network efficiency. TU A measurement of time equal to 1024 microseconds. REFERENCE [1] Part 11. Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications: Enhancements for Higher Throughput [2] Enhanced Wireless Consortium MAC Specification, v1.24 [3] Enhanced Wireless Consortium PHY Specification, v1.27 ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDot11HtMacMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDot11HtMacMIBNotifs = _CiscoDot11HtMacMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 0)
)
_CiscoDot11HtMacMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDot11HtMacMIBObjects = _CiscoDot11HtMacMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1)
)
_CD11HtMacStationConfig_ObjectIdentity = ObjectIdentity
cD11HtMacStationConfig = _CD11HtMacStationConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1)
)
_CD11HtMacStationConfigTable_Object = MibTable
cD11HtMacStationConfigTable = _CD11HtMacStationConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cD11HtMacStationConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacStationConfigTable.setReference("dot11PhyOperationTable, IEEE802dot11-MIB. ")
if mibBuilder.loadTexts:
    cD11HtMacStationConfigTable.setDescription("This table represents the MAC configuration parameters of 802.11n interfaces. There exists in this table, an entry corresponding to each entry in dot11PhyOperationTable where dot11PHYType equals 'ht'(7). ")
_CD11HtMacStationConfigEntry_Object = MibTableRow
cD11HtMacStationConfigEntry = _CD11HtMacStationConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1)
)
cD11HtMacStationConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cD11HtMacStationConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacStationConfigEntry.setDescription("Each Entry represents a conceptual row in ccD11HtMacStationConfigTable and corresponds to the MAC configuration parameters of an 802.11n interface. ")


class _CD11HtMacOperationalMCSSet_Type(OctetString):
    """Custom type cD11HtMacOperationalMCSSet based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_CD11HtMacOperationalMCSSet_Type.__name__ = "OctetString"
_CD11HtMacOperationalMCSSet_Object = MibTableColumn
cD11HtMacOperationalMCSSet = _CD11HtMacOperationalMCSSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 1),
    _CD11HtMacOperationalMCSSet_Type()
)
cD11HtMacOperationalMCSSet.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacOperationalMCSSet.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacOperationalMCSSet.setReference("Part 11: Wireless LAN Medium Access Control (MAC) and Physical Layer (PHY) Specifications Section 7.2.3, Management Frames. ")
if mibBuilder.loadTexts:
    cD11HtMacOperationalMCSSet.setDescription("This object represents the set of MCS at which the station may transmit data. Each bit represents an MCS index and corresponds to a particular data rate. Each MCS shall be within the range from 0 to 127, and shall be supported for receiving data. This value is reported in transmitted Beacon, Probe Request, Probe Response, Association Request, Association Response, Reassociation Request and Reassociation Response frames and is used to indicate which MCS values shall be supported by all the devices in the BSS. When this object is zeroed, it indicates that the other stations in the BSS shall use legacy data rates. ")


class _CD11HtMacMIMOPowerSave_Type(Integer32):
    """Custom type cD11HtMacMIMOPowerSave based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2),
          ("mimo", 3))
    )


_CD11HtMacMIMOPowerSave_Type.__name__ = "Integer32"
_CD11HtMacMIMOPowerSave_Object = MibTableColumn
cD11HtMacMIMOPowerSave = _CD11HtMacMIMOPowerSave_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 2),
    _CD11HtMacMIMOPowerSave_Type()
)
cD11HtMacMIMOPowerSave.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacMIMOPowerSave.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacMIMOPowerSave.setDescription("This object represents the operational power save state of MIMO. The semantics are defined as follows. 'static' - The dot11 interface is operating in static MIMO Power Save mode and hence, other stations should not send MIMO packets destined to this dot11 interface. 'dynamic'- The interface switches out of the MIMO Power Save mode to enable multiple receive chains when an RTS is received and switches back to the single receive-chain mode once the unicast transmission of the MPDU is complete. 'mimo' - The dot11 interface always has multiple receive-chains enabled and hence MIMO packets can always be sent to this interface. ")


class _CD11HtMacNDelayedBlockAckImplemented_Type(TruthValue):
    """Custom type cD11HtMacNDelayedBlockAckImplemented based on TruthValue"""
    defaultValue = 2


_CD11HtMacNDelayedBlockAckImplemented_Type.__name__ = "TruthValue"
_CD11HtMacNDelayedBlockAckImplemented_Object = MibTableColumn
cD11HtMacNDelayedBlockAckImplemented = _CD11HtMacNDelayedBlockAckImplemented_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 3),
    _CD11HtMacNDelayedBlockAckImplemented_Type()
)
cD11HtMacNDelayedBlockAckImplemented.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacNDelayedBlockAckImplemented.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacNDelayedBlockAckImplemented.setDescription("This object, when 'true', indicates that the dot11 interface supports the No-Ack option of the Delayed Block Acknowledgement. ")


class _CD11HtMacMaxAMSDULength_Type(Integer32):
    """Custom type cD11HtMacMaxAMSDULength based on Integer32"""
    defaultValue = 3839

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(3839,
              7935)
        )
    )
    namedValues = NamedValues(
        *(("amsduSize3839", 3839),
          ("amsduSize7935", 7935))
    )


_CD11HtMacMaxAMSDULength_Type.__name__ = "Integer32"
_CD11HtMacMaxAMSDULength_Object = MibTableColumn
cD11HtMacMaxAMSDULength = _CD11HtMacMaxAMSDULength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 4),
    _CD11HtMacMaxAMSDULength_Type()
)
cD11HtMacMaxAMSDULength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacMaxAMSDULength.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacMaxAMSDULength.setDescription("This object represents the supported maximum size of A-MSDU. 'amsduSize3839' - This indicates a maximum size of 3839 octets. 'amsduSize7935' - This indicates a maximum size of 7935 octets. ")


class _CD11HtMacPSMPImplemented_Type(TruthValue):
    """Custom type cD11HtMacPSMPImplemented based on TruthValue"""
    defaultValue = 2


_CD11HtMacPSMPImplemented_Type.__name__ = "TruthValue"
_CD11HtMacPSMPImplemented_Object = MibTableColumn
cD11HtMacPSMPImplemented = _CD11HtMacPSMPImplemented_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 5),
    _CD11HtMacPSMPImplemented_Type()
)
cD11HtMacPSMPImplemented.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacPSMPImplemented.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacPSMPImplemented.setDescription("This object, when 'true', indicates that the dot11 interface is capable of supporting PSMP. ")


class _CD11HtMacSTBCControlFrameImplemented_Type(TruthValue):
    """Custom type cD11HtMacSTBCControlFrameImplemented based on TruthValue"""
    defaultValue = 2


_CD11HtMacSTBCControlFrameImplemented_Type.__name__ = "TruthValue"
_CD11HtMacSTBCControlFrameImplemented_Object = MibTableColumn
cD11HtMacSTBCControlFrameImplemented = _CD11HtMacSTBCControlFrameImplemented_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 6),
    _CD11HtMacSTBCControlFrameImplemented_Type()
)
cD11HtMacSTBCControlFrameImplemented.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacSTBCControlFrameImplemented.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacSTBCControlFrameImplemented.setDescription("This object, when 'true', indicates that the dot11 interface is capable of processing the received STBC control frames. ")


class _CD11HtMacLsigTxOpProtectImplemented_Type(TruthValue):
    """Custom type cD11HtMacLsigTxOpProtectImplemented based on TruthValue"""
    defaultValue = 2


_CD11HtMacLsigTxOpProtectImplemented_Type.__name__ = "TruthValue"
_CD11HtMacLsigTxOpProtectImplemented_Object = MibTableColumn
cD11HtMacLsigTxOpProtectImplemented = _CD11HtMacLsigTxOpProtectImplemented_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 7),
    _CD11HtMacLsigTxOpProtectImplemented_Type()
)
cD11HtMacLsigTxOpProtectImplemented.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacLsigTxOpProtectImplemented.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacLsigTxOpProtectImplemented.setDescription("This object, when 'true', indicates that the dot11 interface is capable of supporting L-SIG TXOP Protection option. ")


class _CD11HtMacMaxRxAMPDUFactor_Type(Integer32):
    """Custom type cD11HtMacMaxRxAMPDUFactor based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3),
    )


_CD11HtMacMaxRxAMPDUFactor_Type.__name__ = "Integer32"
_CD11HtMacMaxRxAMPDUFactor_Object = MibTableColumn
cD11HtMacMaxRxAMPDUFactor = _CD11HtMacMaxRxAMPDUFactor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 8),
    _CD11HtMacMaxRxAMPDUFactor_Type()
)
cD11HtMacMaxRxAMPDUFactor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacMaxRxAMPDUFactor.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacMaxRxAMPDUFactor.setDescription("This object is used to compute the maximum length of the A-MPDU the STA can receive, as follows. maximum length of A-MPDU in octets = 2 ^ ( 13 + cD11HtMacMaxRxAMPDUFactor ) -1. ")


class _CD11HtMacMPDUDensity_Type(Integer32):
    """Custom type cD11HtMacMPDUDensity based on Integer32"""
    defaultValue = 5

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
        *(("noTimeRestriction", 1),
          ("oneEighth", 2),
          ("oneFourth", 3),
          ("half", 4),
          ("one", 5),
          ("two", 6),
          ("four", 7),
          ("eight", 8))
    )


_CD11HtMacMPDUDensity_Type.__name__ = "Integer32"
_CD11HtMacMPDUDensity_Object = MibTableColumn
cD11HtMacMPDUDensity = _CD11HtMacMPDUDensity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 9),
    _CD11HtMacMPDUDensity_Type()
)
cD11HtMacMPDUDensity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacMPDUDensity.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacMPDUDensity.setDescription("This object represents the minimum time between the start of adjacent MPDUs within an A-MPDU. This time is measured at the PHY service access-point; the number of bytes between the start of two consecutive MPDUs in A-MPDU shall be equal or greater than (MPDU-density*PHY-bit-rate)/8. The encoding of the minimum time to this object is as follows. 'noTimeRestriction' - no time restriction between the start of adjacent MPDUs. 'oneEighth' - 1/8 microseconds 'oneFourth' - 1/4 microseconds 'half' - 1/2 microseconds 'one' - 1 microsecond 'two' - 2 microseconds 'four' - 4 microseconds 'eight' - 8 microseconds. ")


class _CD11HtMacPCOImplemented_Type(TruthValue):
    """Custom type cD11HtMacPCOImplemented based on TruthValue"""
    defaultValue = 2


_CD11HtMacPCOImplemented_Type.__name__ = "TruthValue"
_CD11HtMacPCOImplemented_Object = MibTableColumn
cD11HtMacPCOImplemented = _CD11HtMacPCOImplemented_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 10),
    _CD11HtMacPCOImplemented_Type()
)
cD11HtMacPCOImplemented.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacPCOImplemented.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacPCOImplemented.setDescription("This object, when 'true', indicates that the dot11 interface is capable of supporting Phased coexistence operation. ")


class _CD11HtMacTransitionTime_Type(Integer32):
    """Custom type cD11HtMacTransitionTime based on Integer32"""
    defaultValue = 5000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(400,
              1500,
              5000)
        )
    )
    namedValues = NamedValues(
        *(("fourHundred", 400),
          ("oneThousandFiveHundred", 1500),
          ("fiveThousand", 5000))
    )


_CD11HtMacTransitionTime_Type.__name__ = "Integer32"
_CD11HtMacTransitionTime_Object = MibTableColumn
cD11HtMacTransitionTime = _CD11HtMacTransitionTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 11),
    _CD11HtMacTransitionTime_Type()
)
cD11HtMacTransitionTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacTransitionTime.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacTransitionTime.setUnits("microseconds")
if mibBuilder.loadTexts:
    cD11HtMacTransitionTime.setDescription("This object indicates that the minimum transition time within which the STA can switch between 20 MHz channel width and 40 MHz channel width with a high probability. ")


class _CD11HtMacMCSFeedbackImplemented_Type(Integer32):
    """Custom type cD11HtMacMCSFeedbackImplemented based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("unsolicited", 2),
          ("both", 3))
    )


_CD11HtMacMCSFeedbackImplemented_Type.__name__ = "Integer32"
_CD11HtMacMCSFeedbackImplemented_Object = MibTableColumn
cD11HtMacMCSFeedbackImplemented = _CD11HtMacMCSFeedbackImplemented_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 12),
    _CD11HtMacMCSFeedbackImplemented_Type()
)
cD11HtMacMCSFeedbackImplemented.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cD11HtMacMCSFeedbackImplemented.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacMCSFeedbackImplemented.setDescription("This object indicates the MCS feedback capability supported on this 802.11n interface. The semantics are as follows. 'none' - The station does not provide MCS feedback through this interface. 'unsolicited' - The station provides only unsolicited MCS feedback. 'both' - The station provides both solicited as well as unsolicited MCS feedback. ")


class _CD11HtMacAMSDUEnable_Type(TruthValue):
    """Custom type cD11HtMacAMSDUEnable based on TruthValue"""
    defaultValue = 2


_CD11HtMacAMSDUEnable_Type.__name__ = "TruthValue"
_CD11HtMacAMSDUEnable_Object = MibTableColumn
cD11HtMacAMSDUEnable = _CD11HtMacAMSDUEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 13),
    _CD11HtMacAMSDUEnable_Type()
)
cD11HtMacAMSDUEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacAMSDUEnable.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacAMSDUEnable.setDescription("This object represents whether this 802.11n radio can transmit / receive A-MSDUs. ")


class _CD11HtMacAMPDUEnable_Type(TruthValue):
    """Custom type cD11HtMacAMPDUEnable based on TruthValue"""
    defaultValue = 2


_CD11HtMacAMPDUEnable_Type.__name__ = "TruthValue"
_CD11HtMacAMPDUEnable_Object = MibTableColumn
cD11HtMacAMPDUEnable = _CD11HtMacAMPDUEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 1, 1, 1, 14),
    _CD11HtMacAMPDUEnable_Type()
)
cD11HtMacAMPDUEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacAMPDUEnable.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacAMPDUEnable.setDescription("This object represents whether this 802.11n radio can transmit / receive A-MPDUs. ")
_CD11HtMacOperations_ObjectIdentity = ObjectIdentity
cD11HtMacOperations = _CD11HtMacOperations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2)
)
_CD11HtMacOperationTable_Object = MibTable
cD11HtMacOperationTable = _CD11HtMacOperationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cD11HtMacOperationTable.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacOperationTable.setReference("dot11PhyOperationTable, IEEE802dot11-MIB. ")
if mibBuilder.loadTexts:
    cD11HtMacOperationTable.setDescription("This table represents the operational parameters of 802.11n interfaces. Entries in this table are created automatically by the agent corresponding to each 802.11n interface. There exists in this table, an entry corresponding to each entry in dot11PhyOperationTable where dot11PHYType equals 'ht'(7). ")
_CD11HtMacOperationEntry_Object = MibTableRow
cD11HtMacOperationEntry = _CD11HtMacOperationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1)
)
cD11HtMacOperationEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cD11HtMacOperationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacOperationEntry.setDescription("A conceptual row in cD11HtMacOperationTable and represents the operational parameters of an 802.11n interface. ")


class _CD11HtMacOperatingMode_Type(Integer32):
    """Custom type cD11HtMacOperatingMode based on Integer32"""
    defaultValue = 1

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
        *(("pureHt", 1),
          ("optionalProtection", 2),
          ("mandatoryFortyProtection", 3),
          ("mandatoryAllProtection", 4))
    )


_CD11HtMacOperatingMode_Type.__name__ = "Integer32"
_CD11HtMacOperatingMode_Object = MibTableColumn
cD11HtMacOperatingMode = _CD11HtMacOperatingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 1),
    _CD11HtMacOperatingMode_Type()
)
cD11HtMacOperatingMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacOperatingMode.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacOperatingMode.setDescription("This object represents the level of protection to be provided to the data transmissions of 802.11n radios. The semantics are as follows. 'pureHt' - No protection will be provided to the high throughput tranmissions in the BSS started on this interface. This indicates that there will only be those high-throughput devices associated to the AP in the respective BSS. 'optionalProtection' - Protection is optional considering that there could be legacy devices in the control and extension channels. 'mandatoryFortyProtection' - Protection is mandatory for all the 40MHz channel transmissions. 'mandatoryAllProtection' - There are legacy devices in the BSS and hence all high throughput transmissions are mandatorily protected. ")


class _CD11HtMacRIFSMode_Type(TruthValue):
    """Custom type cD11HtMacRIFSMode based on TruthValue"""
    defaultValue = 2


_CD11HtMacRIFSMode_Type.__name__ = "TruthValue"
_CD11HtMacRIFSMode_Object = MibTableColumn
cD11HtMacRIFSMode = _CD11HtMacRIFSMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 2),
    _CD11HtMacRIFSMode_Type()
)
cD11HtMacRIFSMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacRIFSMode.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacRIFSMode.setDescription("This object, when set to 'true', indicates that RIFS mode is allowed in the BSS. ")


class _CD11HtMacPSMPControlledAccess_Type(TruthValue):
    """Custom type cD11HtMacPSMPControlledAccess based on TruthValue"""
    defaultValue = 2


_CD11HtMacPSMPControlledAccess_Type.__name__ = "TruthValue"
_CD11HtMacPSMPControlledAccess_Object = MibTableColumn
cD11HtMacPSMPControlledAccess = _CD11HtMacPSMPControlledAccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 3),
    _CD11HtMacPSMPControlledAccess_Type()
)
cD11HtMacPSMPControlledAccess.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacPSMPControlledAccess.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacPSMPControlledAccess.setDescription("This object, when set to 'true', indicates that the AP accepts associations only from PSMP-enabled clients. ")


class _CD11HtMacServiceIntervalGranularity_Type(Integer32):
    """Custom type cD11HtMacServiceIntervalGranularity based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_CD11HtMacServiceIntervalGranularity_Type.__name__ = "Integer32"
_CD11HtMacServiceIntervalGranularity_Object = MibTableColumn
cD11HtMacServiceIntervalGranularity = _CD11HtMacServiceIntervalGranularity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 4),
    _CD11HtMacServiceIntervalGranularity_Type()
)
cD11HtMacServiceIntervalGranularity.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacServiceIntervalGranularity.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacServiceIntervalGranularity.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cD11HtMacServiceIntervalGranularity.setDescription("This object represents the service interval granularity to be used for scheduled PSMP. The value of the granularity is given by (cD11HtMacServiceIntervalGranularity+1)*5 milliseconds. ")


class _CD11HtMacDualCTSProtection_Type(TruthValue):
    """Custom type cD11HtMacDualCTSProtection based on TruthValue"""
    defaultValue = 2


_CD11HtMacDualCTSProtection_Type.__name__ = "TruthValue"
_CD11HtMacDualCTSProtection_Object = MibTableColumn
cD11HtMacDualCTSProtection = _CD11HtMacDualCTSProtection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 5),
    _CD11HtMacDualCTSProtection_Type()
)
cD11HtMacDualCTSProtection.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacDualCTSProtection.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacDualCTSProtection.setDescription("This object, when set to 'true', indicates that the AP uses dual CTS protection to protect the regular and the STBC transmissions. ")


class _CD11HtMacLSigTxOpFullProtectionEnabled_Type(TruthValue):
    """Custom type cD11HtMacLSigTxOpFullProtectionEnabled based on TruthValue"""
    defaultValue = 2


_CD11HtMacLSigTxOpFullProtectionEnabled_Type.__name__ = "TruthValue"
_CD11HtMacLSigTxOpFullProtectionEnabled_Object = MibTableColumn
cD11HtMacLSigTxOpFullProtectionEnabled = _CD11HtMacLSigTxOpFullProtectionEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 6),
    _CD11HtMacLSigTxOpFullProtectionEnabled_Type()
)
cD11HtMacLSigTxOpFullProtectionEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacLSigTxOpFullProtectionEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacLSigTxOpFullProtectionEnabled.setDescription("This object, when set to 'true', indicates that the LSIG-TXOP Protection is currently enabled on the AP. ")


class _CD11HtMacNonGFEntitiesPresent_Type(TruthValue):
    """Custom type cD11HtMacNonGFEntitiesPresent based on TruthValue"""
    defaultValue = 2


_CD11HtMacNonGFEntitiesPresent_Type.__name__ = "TruthValue"
_CD11HtMacNonGFEntitiesPresent_Object = MibTableColumn
cD11HtMacNonGFEntitiesPresent = _CD11HtMacNonGFEntitiesPresent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 7),
    _CD11HtMacNonGFEntitiesPresent_Type()
)
cD11HtMacNonGFEntitiesPresent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacNonGFEntitiesPresent.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacNonGFEntitiesPresent.setDescription("This object, when set to 'true', indicates that Non-GreenField clients are present in the BSS. ")


class _CD11HtMacPCOActivated_Type(TruthValue):
    """Custom type cD11HtMacPCOActivated based on TruthValue"""
    defaultValue = 2


_CD11HtMacPCOActivated_Type.__name__ = "TruthValue"
_CD11HtMacPCOActivated_Object = MibTableColumn
cD11HtMacPCOActivated = _CD11HtMacPCOActivated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 8),
    _CD11HtMacPCOActivated_Type()
)
cD11HtMacPCOActivated.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacPCOActivated.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacPCOActivated.setDescription("This object, when set to 'true', indicates that the PCO is activated. ")


class _CD11HtMacPCO20MaxDuration_Type(Integer32):
    """Custom type cD11HtMacPCO20MaxDuration based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CD11HtMacPCO20MaxDuration_Type.__name__ = "Integer32"
_CD11HtMacPCO20MaxDuration_Object = MibTableColumn
cD11HtMacPCO20MaxDuration = _CD11HtMacPCO20MaxDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 9),
    _CD11HtMacPCO20MaxDuration_Type()
)
cD11HtMacPCO20MaxDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacPCO20MaxDuration.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacPCO20MaxDuration.setUnits("TU")
if mibBuilder.loadTexts:
    cD11HtMacPCO20MaxDuration.setDescription("This object represents the maximum duration of 20 MHz phase in TU under PCO operation. The value of this object shall be equal to or larger than cD11HtMacPCO20MinDuration. ")


class _CD11HtMacPCO40MaxDuration_Type(Integer32):
    """Custom type cD11HtMacPCO40MaxDuration based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CD11HtMacPCO40MaxDuration_Type.__name__ = "Integer32"
_CD11HtMacPCO40MaxDuration_Object = MibTableColumn
cD11HtMacPCO40MaxDuration = _CD11HtMacPCO40MaxDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 10),
    _CD11HtMacPCO40MaxDuration_Type()
)
cD11HtMacPCO40MaxDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacPCO40MaxDuration.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacPCO40MaxDuration.setUnits("TU")
if mibBuilder.loadTexts:
    cD11HtMacPCO40MaxDuration.setDescription("This object represents the maximum duration of 40 MHz phase in TU under PCO operation. The value of this object shall be equal to or larger than cD11HtMacPCO40MinDuration. ")


class _CD11HtMacPCO20MinDuration_Type(Integer32):
    """Custom type cD11HtMacPCO20MinDuration based on Integer32"""
    defaultValue = 40

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CD11HtMacPCO20MinDuration_Type.__name__ = "Integer32"
_CD11HtMacPCO20MinDuration_Object = MibTableColumn
cD11HtMacPCO20MinDuration = _CD11HtMacPCO20MinDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 11),
    _CD11HtMacPCO20MinDuration_Type()
)
cD11HtMacPCO20MinDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacPCO20MinDuration.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacPCO20MinDuration.setUnits("TU")
if mibBuilder.loadTexts:
    cD11HtMacPCO20MinDuration.setDescription("This object represents the minimum duration of 20 MHz phase in TU under PCO operation. ")


class _CD11HtMacPCO40MinDuration_Type(Integer32):
    """Custom type cD11HtMacPCO40MinDuration based on Integer32"""
    defaultValue = 40

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CD11HtMacPCO40MinDuration_Type.__name__ = "Integer32"
_CD11HtMacPCO40MinDuration_Object = MibTableColumn
cD11HtMacPCO40MinDuration = _CD11HtMacPCO40MinDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 1, 2, 1, 1, 12),
    _CD11HtMacPCO40MinDuration_Type()
)
cD11HtMacPCO40MinDuration.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cD11HtMacPCO40MinDuration.setStatus("current")
if mibBuilder.loadTexts:
    cD11HtMacPCO40MinDuration.setUnits("TU")
if mibBuilder.loadTexts:
    cD11HtMacPCO40MinDuration.setDescription("This object represents the minimum duration of 40 MHz phase in TU under PCO operation. ")
_CiscoDot11HtMacMIBConform_ObjectIdentity = ObjectIdentity
ciscoDot11HtMacMIBConform = _CiscoDot11HtMacMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 2)
)
_CiscoDot11HtMacMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDot11HtMacMIBCompliances = _CiscoDot11HtMacMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 2, 1)
)
_CiscoDot11HtMacMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDot11HtMacMIBGroups = _CiscoDot11HtMacMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 2, 2)
)

# Managed Objects groups

ciscoDot11HtMacStationConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 2, 2, 1)
)
ciscoDot11HtMacStationConfigGroup.setObjects(
      *(("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacOperationalMCSSet"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacMIMOPowerSave"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacNDelayedBlockAckImplemented"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacMaxAMSDULength"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacPSMPImplemented"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacSTBCControlFrameImplemented"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacLsigTxOpProtectImplemented"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacMaxRxAMPDUFactor"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacMPDUDensity"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacPCOImplemented"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacTransitionTime"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacMCSFeedbackImplemented"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacAMSDUEnable"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacAMPDUEnable"))
)
if mibBuilder.loadTexts:
    ciscoDot11HtMacStationConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDot11HtMacStationConfigGroup.setDescription("This collection of objects represent the MAC configuration parameters of 802.11n radio interfaces. ")

ciscoDot11HtMacOperationsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 2, 2, 2)
)
ciscoDot11HtMacOperationsGroup.setObjects(
      *(("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacOperatingMode"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacRIFSMode"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacPSMPControlledAccess"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacServiceIntervalGranularity"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacDualCTSProtection"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacLSigTxOpFullProtectionEnabled"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacNonGFEntitiesPresent"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacPCOActivated"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacPCO40MaxDuration"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacPCO20MaxDuration"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacPCO40MinDuration"),
        ("CISCO-DOT11-HT-MAC-MIB", "cD11HtMacPCO20MinDuration"))
)
if mibBuilder.loadTexts:
    ciscoDot11HtMacOperationsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDot11HtMacOperationsGroup.setDescription("This collection of objects represent the MAC operational parameters of 802.11n radio interfaces. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cD11HtMacCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 626, 2, 1, 1)
)
cD11HtMacCompliance.setObjects(
      *(("CISCO-DOT11-HT-MAC-MIB", "ciscoDot11HtMacStationConfigGroup"),
        ("CISCO-DOT11-HT-MAC-MIB", "ciscoDot11HtMacOperationsGroup"))
)
if mibBuilder.loadTexts:
    cD11HtMacCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cD11HtMacCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoDot11HtMacMIB module. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DOT11-HT-MAC-MIB",
    **{"ciscoDot11HtMacMIB": ciscoDot11HtMacMIB,
       "ciscoDot11HtMacMIBNotifs": ciscoDot11HtMacMIBNotifs,
       "ciscoDot11HtMacMIBObjects": ciscoDot11HtMacMIBObjects,
       "cD11HtMacStationConfig": cD11HtMacStationConfig,
       "cD11HtMacStationConfigTable": cD11HtMacStationConfigTable,
       "cD11HtMacStationConfigEntry": cD11HtMacStationConfigEntry,
       "cD11HtMacOperationalMCSSet": cD11HtMacOperationalMCSSet,
       "cD11HtMacMIMOPowerSave": cD11HtMacMIMOPowerSave,
       "cD11HtMacNDelayedBlockAckImplemented": cD11HtMacNDelayedBlockAckImplemented,
       "cD11HtMacMaxAMSDULength": cD11HtMacMaxAMSDULength,
       "cD11HtMacPSMPImplemented": cD11HtMacPSMPImplemented,
       "cD11HtMacSTBCControlFrameImplemented": cD11HtMacSTBCControlFrameImplemented,
       "cD11HtMacLsigTxOpProtectImplemented": cD11HtMacLsigTxOpProtectImplemented,
       "cD11HtMacMaxRxAMPDUFactor": cD11HtMacMaxRxAMPDUFactor,
       "cD11HtMacMPDUDensity": cD11HtMacMPDUDensity,
       "cD11HtMacPCOImplemented": cD11HtMacPCOImplemented,
       "cD11HtMacTransitionTime": cD11HtMacTransitionTime,
       "cD11HtMacMCSFeedbackImplemented": cD11HtMacMCSFeedbackImplemented,
       "cD11HtMacAMSDUEnable": cD11HtMacAMSDUEnable,
       "cD11HtMacAMPDUEnable": cD11HtMacAMPDUEnable,
       "cD11HtMacOperations": cD11HtMacOperations,
       "cD11HtMacOperationTable": cD11HtMacOperationTable,
       "cD11HtMacOperationEntry": cD11HtMacOperationEntry,
       "cD11HtMacOperatingMode": cD11HtMacOperatingMode,
       "cD11HtMacRIFSMode": cD11HtMacRIFSMode,
       "cD11HtMacPSMPControlledAccess": cD11HtMacPSMPControlledAccess,
       "cD11HtMacServiceIntervalGranularity": cD11HtMacServiceIntervalGranularity,
       "cD11HtMacDualCTSProtection": cD11HtMacDualCTSProtection,
       "cD11HtMacLSigTxOpFullProtectionEnabled": cD11HtMacLSigTxOpFullProtectionEnabled,
       "cD11HtMacNonGFEntitiesPresent": cD11HtMacNonGFEntitiesPresent,
       "cD11HtMacPCOActivated": cD11HtMacPCOActivated,
       "cD11HtMacPCO20MaxDuration": cD11HtMacPCO20MaxDuration,
       "cD11HtMacPCO40MaxDuration": cD11HtMacPCO40MaxDuration,
       "cD11HtMacPCO20MinDuration": cD11HtMacPCO20MinDuration,
       "cD11HtMacPCO40MinDuration": cD11HtMacPCO40MinDuration,
       "ciscoDot11HtMacMIBConform": ciscoDot11HtMacMIBConform,
       "ciscoDot11HtMacMIBCompliances": ciscoDot11HtMacMIBCompliances,
       "cD11HtMacCompliance": cD11HtMacCompliance,
       "ciscoDot11HtMacMIBGroups": ciscoDot11HtMacMIBGroups,
       "ciscoDot11HtMacStationConfigGroup": ciscoDot11HtMacStationConfigGroup,
       "ciscoDot11HtMacOperationsGroup": ciscoDot11HtMacOperationsGroup}
)
