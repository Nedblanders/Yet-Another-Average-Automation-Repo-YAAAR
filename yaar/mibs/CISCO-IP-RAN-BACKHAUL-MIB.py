# SNMP MIB module (CISCO-IP-RAN-BACKHAUL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-RAN-BACKHAUL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:09 2026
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
 InterfaceIndexOrZero,
 ifDescr,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
    "InterfaceIndexOrZero",
    "ifDescr",
    "ifIndex")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

(PerfCurrentCount,
 PerfIntervalCount) = mibBuilder.importSymbols(
    "PerfHist-TC-MIB",
    "PerfCurrentCount",
    "PerfIntervalCount")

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

(AutonomousType,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIpRanBackHaulMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483)
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIB.setRevisions(
        ("2010-03-24 00:00",
         "2007-05-30 00:00",
         "2006-08-25 00:00",
         "2005-10-18 00:00",
         "2005-09-13 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIB.setLastUpdated("201005040000Z")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIB.setContactInfo("Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ran-o@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIB.setDescription("This MIB provides information on the IP-RAN traffic from cell site to aggregation site in the following situations. In an GSM environment the cell site will be the Base station Transceiver System(BTS) and the aggregation site will be the Base Station Controller(BSC). In the UMTS environment the cell site will be the B-Node and the aggregation site will Radio Network Controller(RNC). There are two typical type backhaul, also know as longhaul, links. The traditional backhaul connection consists of a PPP multilink containing two or more E1 or T1 links or ATM or ATM/IMA. The alternate backhaul is traffic transported using IP cloud. Simple back-to-back configuration --------------------------------- This setup consists of two devices that support a limited number of GSM and UMTS links. They are deployed in pairs and inserted between the existing BTS device and BSC device. BTS site BSC site GSM-Abis GSM-Abis ----|||||||| Backhaul ||||||||---- ----| |---------------| |---- ----| |---------------| |---- |||||||| |||||||| RNC B-Node site RNC UMTS UMTS ----|||||||| Backhaul ||||||||---- ----| |---------------| |---- ----| |---------------| |---- |||||||| |||||||| | | |-----------------------| Alternate backhaul over IP cloud Aggregate node configuration ---------------------------- This configuration consists of one aggregate node located at BSC site and several devices at BTS sites. The aggregate device has a seperate backhaul link to each BTS site. BTS site BSC site Aggregate GSM GSM ----|||||||| Backhaul ||||||||---- ----| |---------------| |---- ----| |---------------| |---- |||||||| | | . | | . . | | . GSM . | | . ----|||||||| Backhaul | |---- ----| |---------------| |---- ----| |---------------| |---- |||||||| |||||||| RNC B-Node UMTS UMTS ----|||||||| Backhaul ||||||||---- ----| |---------------| |---- ----| |---------------| |---- |||||||| | | | Alternate | | | .... | | -------. . | | . IP . | | . Cloud.-----| | . . | | -------. . | | | ...... | | | Backhaul | | UMTS | | | ----|||||||| Backhaul | |---- ----| |---------------| |---- ----| |---------------| |---- |||||||| |||||||| Compression Multiplexing | BSC <---------->|||||||| V ||||||||<---------->BTS . GSM . | |<---->| | . GSM . . A(bis) . | |<---->| | . A(bis) . <---------->|||||||| ||||||||<----------> A A | | ShortHaul BackHaul Multiple E1/T1 Back Haul Links Entries in these tables cannot be created or deleted by the network management system. All entries are created or deleted by the agent. Shorthaul interfaces support the following protocols. Protocol ifType -------- ---------------------------- GSM-Abis propPointToPointSerial(22) UMTS-iub atm(37) UMTS/IMA atmSubInterface(134) aal5(49) ifType.44 = atmIma(107) The following list provides the currently allowed backhaul interfaces types. Additional interfaces types will be added as they are supported. ifType --------------------------- ethernetCsmacd(6) ppp(23) as Multilink bundle pppMultilinkBundle(108) In order to manage the IP-RAN optimization solution, two key factors must be monitored. The first and most important is the amount of traffic sent over the backhaul interface. The second is compression efficiency which has a direct impact amount of traffic placed backhaul link. MIB Structure ------------- The MIB has the following structure. Shorthaul information tables: cirbhInfoTable Shorthaul Alarm Information tables cirbhGsmAlarmTable cirbhUmtsConnectionTable cirbhUmtsAlarmTable Shorthaul statistics tables cirbhStatsTable cirbhErrorsTable(deprecated) cirbhShortHaulHistoryTable(obsolete) cirbhCongestionTable cirbhGsmErrorsTable(replaces cirbhErrorsTable) cirbhUmtsErrorsTable(replaces cirbhErrorsTable) Backhaul information tables cirbhBackHaulTable(obsolete) Backhaul statistics tables cirbhBackHaulHistoryTable(obsolete) cirbhBackHaulStatsTable(obsolete) cirbhBackHaulStatsHistoryTable(deprecated) Abbreviations: A-bis Interface between BSC and BTS AAL2 ATM Adaptation Layer type 2 AAL5 ATM Adaptation Layer type 5 AIM Advanced Interface Module AgNode Aggregation Node ALCAP Access Link Control Application Part AMR Adaptive Multi-Rate speech codec ATM Asynchronous Transfer Mode BCH Broadcast Channel BSC Base Station Controller. BTS Base Station Transceiver System CDF CID Definition Field CID Channel IDentification CPCH Common Packet Channel DCH Dedicated Channel DSCH Downlink Shared Channel DTX Discontinuous Transmission (mechanism) FACH Forward Link Access Channel GSM Global System for Mobile communications IMA Inverse Multiplexing for ATM Iub Node B to RNC interface OC3 Optical Carrier 3 OSF OffSet Field LAPD Link Access Protocol on Dm Channel O&M Operations and Maintenance MLPPP Multi-Link PPP MS Mobile Station (Handset) NBAP Node B Application Part NNI Network to Network Interface Node-B Node B PCH Paging Channel PVC Permanent Virtual Circuit RAN Radio Access Network SVC Switched Virtual Circuit RACH Random Access Channel RNC Radio Network Controller SAR Segment Assembly Reassembly SDC Traffic Channel SDH Signaling Channel SPVC Soft Permanent Virtual Circuit SSCOP Service Specific Connection Oriented Protocol STC Signaling Transport Converter STM-1 Synchronous Transport Module type 1 TRAU Transcoder Unit UMTS Universal Mobile Telecommunications System UNI User to Network Interface USCH Uplink Shared Channel UTRAN UMTS Terrestrial Radio Access Network VCI Virtual Channel Identifier VPI Virtual Path Identifier")


# Types definitions


# TEXTUAL-CONVENTIONS



class CirbhAlarmState(TextualConvention, Integer32):
    status = "current"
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
        *(("blue", 1),
          ("green", 2),
          ("red", 3),
          ("yellow", 4),
          ("unavailable", 5))
    )

    if mibBuilder.loadTexts:
        description = "Alarm states of local and remote interfaces. These states apply to both GSM and UMTS interfaces. 'blue' - Indicates a problem at the remote end. The alarm generate by the remote interface in the E1/T1 data stream is sent and no other action is required. 'green' - No alarm. 'red' - Indicates local interface problem. A-bis: The interface has not received synchronization from the GSM device. Device stops transmitting backhaul samples. 'yellow' - Indicates receive problem in the local device. The remote device stops transmitting backhaul data and indicates a blue alarm. 'unavailable' - Indicates the alarms state is not available. This state only applies to remote and occurs when peer connection is inactive."


class CirbhBackHaulUtilization(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "A percentage representing the average utilization of backhaul interface."


class CirbhBackHaulUtilizationState(TextualConvention, Integer32):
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
        *(("acceptable", 1),
          ("warning", 2),
          ("overloaded", 3))
    )

    if mibBuilder.loadTexts:
        description = "BackHaul Utilization State: 'acceptable' - traffic for a specified direction is at the acceptable level. 'warning' - traffic for a specified direction is above acceptable level but below the overloaded level. 'overloaded' - traffic for a specified direction has reached or exceeds overloaded level"


class CirbhCommpressInterfaceRate(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "The traffic rate of data received from GSM or UMTS interface after data has been compressed. The transmission compressed interface rate is calculated after data compression and prior to transmission on backhaul. The receive compression interface rate is calculated after data is received and prior to decompression."


class CirbhConnectGsmState(TextualConvention, Integer32):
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
              7)
        )
    )
    namedValues = NamedValues(
        *(("connected", 1),
          ("disconnected", 2),
          ("sendConnect", 3),
          ("recConnect", 4),
          ("connectedRej", 5),
          ("ackConnect", 6),
          ("connectedCheck", 7))
    )

    if mibBuilder.loadTexts:
        description = "The state of the GSM connection: 'connected' - The device is monitoring local and remote alarm status. 'disconnected' - The system ignores the local alarm status. The local transmitter on the short-haul is disabled. Capability messages are transmitted to the remote describing the provisioning. The system stays disconnected until the remote capabilities are known and the peer state is transitioned to connected. 'sendConnect' - One or more attempts have been made to connect to remote peer. 'recConnect' - The local-peer has received a connect request from the remote-peer. 'connectedRej' - Connection was rejected. 'ackConnect' - The initial connect request was sent and acknowledged by remote-peer. The local-peer is now waiting for a connect request from the remote-peer. 'connectedCheck' - The local-peer has reason to believe its remote-peer has failed. Additional tests are being processed to verify peer's state."


class CirbhConnectUmtsState(TextualConvention, Integer32):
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
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("init", 1),
          ("starting", 2),
          ("closed", 3),
          ("stopped", 4),
          ("closing", 5),
          ("stopping", 6),
          ("connectSent", 7),
          ("ackReceived", 8),
          ("ackSent", 9),
          ("open", 10))
    )

    if mibBuilder.loadTexts:
        description = "The state of the UMTS connection: 'init' - The connection is starting initialization process. 'starting' - The shorthaul interface is administratively active but the backhaul interface is down. 'closed' - The backhaul interface is active but shorthaul is administratively closed. 'stopped' - Unable to connect to peer in specified time interval. Additional attempts will be tried based on peer request or restart timers. 'closing' - Connection closed by administration request. 'stopping' - Connection shutdown by peer's Term-Request. Will transition to stopped state. 'connectSent' - Connection request sent to peer. 'ackReceived' - Connection request sent and acknowledgement has been received from peer. Now waiting for peer's connection request. 'ackSent' - Connection request received and acknowledgement has been sent to peer. Connection request sent and waiting for peer's acknowledgement. 'open' - Connection open and available for traffic."


class CirbhHistoryIndex(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "The system maintains a system wide counter that is incremented once a second. All tables that store historical informations should use the provided integer to that data from different tables can be easily compared and referenced. The implementations should ensure that the counters will not wrap and is only reset when device is reloaded."


class CirbhProtocol(TextualConvention, Integer32):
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
        *(("undefined", 1),
          ("gsmAbis", 2),
          ("umtsIub", 3))
    )

    if mibBuilder.loadTexts:
        description = "The protocol used between BSC and BTS. 'undefined' : Protocol not defined. 'gsmAbis' : Global System for Mobile communications A-bis Interface between BSC and BTS. 'umtsIub' : Universal Mobile Telecommunications System Node B to RNC interface."


class CirbhRawInterfaceRate(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "The rate of traffic, in bits per second, on an interface in a particular direction prior to optimization for the following flows: Traffic received on UMTS or GSM-Abis interface prior to compression and placement on backhaul interface(Multilink). Traffic received from backhaul interface(Multilink) after decompression prior to transmittion on UMTS or GSM-Abis interface."


class CirbhRedundancyState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("standby", 2))
    )

    if mibBuilder.loadTexts:
        description = "The Redundancy State of an interface. Used to indicate which device was current owner of interface. 'active' - Active owner of interface. 'standby' - Standby owner of interface."


class CirbhShortHaulUtilization(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A percentage representing the average load over one second as a percent of E1 or T1."


class CirbhTrafficDirection(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("receive", 1),
          ("transmit", 2))
    )

    if mibBuilder.loadTexts:
        description = "Direction of traffic on an interface."


class CirbhTrafficType(TextualConvention, Integer32):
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
        *(("all", 1),
          ("gsm", 2),
          ("umts", 3))
    )

    if mibBuilder.loadTexts:
        description = "The types of traffic on backhaul interface. 'all' - All types of traffic 'gsm' - Only GSM based traffic 'umts' - Only UMTS based traffic"


# MIB Managed Objects in the order of their OIDs

_CiscoIpRanBackHaulMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIpRanBackHaulMIBNotifs = _CiscoIpRanBackHaulMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 0)
)
_CiscoIpRanBackHaulMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpRanBackHaulMIBObjects = _CiscoIpRanBackHaulMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1)
)
_CirbhScalars_ObjectIdentity = ObjectIdentity
cirbhScalars = _CirbhScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 1)
)


class _CirbhSnmpTrafficMode_Type(Integer32):
    """Custom type cirbhSnmpTrafficMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("undefined", 1),
          ("inBand", 2),
          ("outOfBand", 3))
    )


_CirbhSnmpTrafficMode_Type.__name__ = "Integer32"
_CirbhSnmpTrafficMode_Object = MibScalar
cirbhSnmpTrafficMode = _CirbhSnmpTrafficMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 1, 1),
    _CirbhSnmpTrafficMode_Type()
)
cirbhSnmpTrafficMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhSnmpTrafficMode.setStatus("current")
if mibBuilder.loadTexts:
    cirbhSnmpTrafficMode.setDescription("This object describes the mode of SNMP traffic for this device in relationship to connectivity to network management station. This will be used to define default behavior for the device based on the on available bandwidth for management. 'undefined' : Traffic mode is not defined. 'inBand' : SNMP traffic uses same physical interfaces as voice traffic. 'outOfBand' : SNMP traffic does not use same physical interfaces as voice traffic.")


class _CirbhLocation_Type(Integer32):
    """Custom type cirbhLocation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("undefined", 1),
          ("aggSite", 2),
          ("cellSite", 3))
    )


_CirbhLocation_Type.__name__ = "Integer32"
_CirbhLocation_Object = MibScalar
cirbhLocation = _CirbhLocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 1, 2),
    _CirbhLocation_Type()
)
cirbhLocation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhLocation.setStatus("current")
if mibBuilder.loadTexts:
    cirbhLocation.setDescription("This object provides information on location of the device to aid in topology display. 'undefined' : not defined. 'aggSite' : Located at Base Station Controller or or Radio Network Controller site. 'cellSite' : Located at Base Station Transceiver System or Node B site.")


class _CirbhBackHaulStatsInterval_Type(Unsigned32):
    """Custom type cirbhBackHaulStatsInterval based on Unsigned32"""
    defaultValue = 900

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 3600),
    )


_CirbhBackHaulStatsInterval_Type.__name__ = "Unsigned32"
_CirbhBackHaulStatsInterval_Object = MibScalar
cirbhBackHaulStatsInterval = _CirbhBackHaulStatsInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 1, 3),
    _CirbhBackHaulStatsInterval_Type()
)
cirbhBackHaulStatsInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsInterval.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsInterval.setDescription("The length of the interval used to collect statistics in the cirbhBackHaulStatsTable.")


class _CirbhBackHaulStatsEntries_Type(Unsigned32):
    """Custom type cirbhBackHaulStatsEntries based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(4, 100),
    )


_CirbhBackHaulStatsEntries_Type.__name__ = "Unsigned32"
_CirbhBackHaulStatsEntries_Object = MibScalar
cirbhBackHaulStatsEntries = _CirbhBackHaulStatsEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 1, 4),
    _CirbhBackHaulStatsEntries_Type()
)
cirbhBackHaulStatsEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsEntries.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsEntries.setUnits("entries")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsEntries.setDescription("The maximum number of entries in the cirbhBackHaulStatsTable table.")


class _CirbhBackHaulAcceptableThreshold_Type(Unsigned32):
    """Custom type cirbhBackHaulAcceptableThreshold based on Unsigned32"""
    defaultValue = 60

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(20, 100),
    )


_CirbhBackHaulAcceptableThreshold_Type.__name__ = "Unsigned32"
_CirbhBackHaulAcceptableThreshold_Object = MibScalar
cirbhBackHaulAcceptableThreshold = _CirbhBackHaulAcceptableThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 1, 5),
    _CirbhBackHaulAcceptableThreshold_Type()
)
cirbhBackHaulAcceptableThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhBackHaulAcceptableThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhBackHaulAcceptableThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulAcceptableThreshold.setDescription("This object is used to specify a level of traffic below which the instances of the cirbhBackHaulRcvdUtilState and cirbhBackHaulSentUtilState objects are marked as 'acceptable'. All changes to this threshold will take effect at the end of the current interval. The value for this object must be less than the values specified by cirbhBackHaulOverloadedThreshold and cirbhBackHaulWarningThreshold objects.")


class _CirbhBackHaulWarningThreshold_Type(Unsigned32):
    """Custom type cirbhBackHaulWarningThreshold based on Unsigned32"""
    defaultValue = 70

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(30, 100),
    )


_CirbhBackHaulWarningThreshold_Type.__name__ = "Unsigned32"
_CirbhBackHaulWarningThreshold_Object = MibScalar
cirbhBackHaulWarningThreshold = _CirbhBackHaulWarningThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 1, 6),
    _CirbhBackHaulWarningThreshold_Type()
)
cirbhBackHaulWarningThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhBackHaulWarningThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhBackHaulWarningThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulWarningThreshold.setDescription("This object is used to specify a level of traffic were the instances of the cirbhBackHaulRcvdUtilState and cirbhBackHaulSentUtilState objects are marked as 'warning'. All changes to this threshold will take effect at the end of the current interval. The value for this object must be greater than the value specified for the cirbhBackHaulAcceptableThreshold object. Also, the value for this object must be less than or equal to value of the cirbhBackHaulOverloadedThreshold object.")


class _CirbhBackHaulOverloadedThreshold_Type(Unsigned32):
    """Custom type cirbhBackHaulOverloadedThreshold based on Unsigned32"""
    defaultValue = 80

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(40, 100),
    )


_CirbhBackHaulOverloadedThreshold_Type.__name__ = "Unsigned32"
_CirbhBackHaulOverloadedThreshold_Object = MibScalar
cirbhBackHaulOverloadedThreshold = _CirbhBackHaulOverloadedThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 1, 7),
    _CirbhBackHaulOverloadedThreshold_Type()
)
cirbhBackHaulOverloadedThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhBackHaulOverloadedThreshold.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhBackHaulOverloadedThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulOverloadedThreshold.setDescription("This object is used to specify a level of traffic were the instances of the cirbhBackHaulRcvdUtilState and cirbhBackHaulSentUtilState objects are marked as 'overloaded'. Changes to this threshold will take effect at the end of the current interval. The value for this object must be greater than the value specified for the cirbhBackHaulAcceptableThreshold object. Also, the value for this object must be greater than or equal to value of the cirbhBackHaulWarningThreshold object. This object will be used to determine the state of the cirbhBackHaulRcvdUtilState and cirbhBackHaulSentUtilState objects.")


class _CirbhBackHaulUtilInterval_Type(Unsigned32):
    """Custom type cirbhBackHaulUtilInterval based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(60, 3600),
    )


_CirbhBackHaulUtilInterval_Type.__name__ = "Unsigned32"
_CirbhBackHaulUtilInterval_Object = MibScalar
cirbhBackHaulUtilInterval = _CirbhBackHaulUtilInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 1, 8),
    _CirbhBackHaulUtilInterval_Type()
)
cirbhBackHaulUtilInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhBackHaulUtilInterval.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhBackHaulUtilInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhBackHaulUtilInterval.setDescription("The length of the interval used to suppress generation of the ciscoIpRanBackHaulRcvdUtil and ciscoIpRanBackHaulSentUtil notifications. Notification will not be suppressed when zero value is specified.")
_CirbhObjects_ObjectIdentity = ObjectIdentity
cirbhObjects = _CirbhObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2)
)
_CirbhShortHaul_ObjectIdentity = ObjectIdentity
cirbhShortHaul = _CirbhShortHaul_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1)
)
_CirbhShortHaulInfo_ObjectIdentity = ObjectIdentity
cirbhShortHaulInfo = _CirbhShortHaulInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1)
)
_CirbhInfoTable_Object = MibTable
cirbhInfoTable = _CirbhInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cirbhInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoTable.setDescription("This table provides information on interface used to establish shorthaul connection to BTS or BSC or node B site.")
_CirbhInfoTableEntry_Object = MibTableRow
cirbhInfoTableEntry = _CirbhInfoTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1)
)
cirbhInfoTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhInfoTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoTableEntry.setDescription("Each entry describes the information used to route GSM and UMTS packets across backhaul for a single GSM or UMTS link.")
_CirbhInfoProtocol_Type = CirbhProtocol
_CirbhInfoProtocol_Object = MibTableColumn
cirbhInfoProtocol = _CirbhInfoProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 1),
    _CirbhInfoProtocol_Type()
)
cirbhInfoProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoProtocol.setReference("GSM-Abis - 3GPP TS 08.60 V8.2.1 (Rel99) GSM A-bis specification for FR, EFR and AMR UMTS-Iub - 3GPP TS 25.302")
if mibBuilder.loadTexts:
    cirbhInfoProtocol.setDescription("Protocol used to indicate type of shorthaul.")
_CirbhInfoLocalAddrType_Type = InetAddressType
_CirbhInfoLocalAddrType_Object = MibTableColumn
cirbhInfoLocalAddrType = _CirbhInfoLocalAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 2),
    _CirbhInfoLocalAddrType_Type()
)
cirbhInfoLocalAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoLocalAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoLocalAddrType.setDescription("The type of address specified in the corresponding instance of cirbhConfigLocalIpAddr object.")
_CirbhInfoLocalAddr_Type = InetAddress
_CirbhInfoLocalAddr_Object = MibTableColumn
cirbhInfoLocalAddr = _CirbhInfoLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 3),
    _CirbhInfoLocalAddr_Type()
)
cirbhInfoLocalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoLocalAddr.setDescription("The local address used to route traffic across backhaul.")
_CirbhInfoLocalPortNumber_Type = InetPortNumber
_CirbhInfoLocalPortNumber_Object = MibTableColumn
cirbhInfoLocalPortNumber = _CirbhInfoLocalPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 4),
    _CirbhInfoLocalPortNumber_Type()
)
cirbhInfoLocalPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoLocalPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoLocalPortNumber.setDescription("The local port number used to distinguish traffic from this interface when transported over backhaul connection.")
_CirbhInfoRemoteAddrType_Type = InetAddressType
_CirbhInfoRemoteAddrType_Object = MibTableColumn
cirbhInfoRemoteAddrType = _CirbhInfoRemoteAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 5),
    _CirbhInfoRemoteAddrType_Type()
)
cirbhInfoRemoteAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoRemoteAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoRemoteAddrType.setDescription("The type of address in the in the corresponding instance of the cirbhInfoRemoteAddr object.")
_CirbhInfoRemoteAddr_Type = InetAddress
_CirbhInfoRemoteAddr_Object = MibTableColumn
cirbhInfoRemoteAddr = _CirbhInfoRemoteAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 6),
    _CirbhInfoRemoteAddr_Type()
)
cirbhInfoRemoteAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoRemoteAddr.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoRemoteAddr.setDescription("The remote IP address used to route traffic across backhaul.")
_CirbhInfoRemotePortNumber_Type = InetPortNumber
_CirbhInfoRemotePortNumber_Object = MibTableColumn
cirbhInfoRemotePortNumber = _CirbhInfoRemotePortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 7),
    _CirbhInfoRemotePortNumber_Type()
)
cirbhInfoRemotePortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoRemotePortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoRemotePortNumber.setDescription("The remote port number used to distinguish traffic from this interface when transported over backhaul connection.")
_CirbhInfoAdjectSerialNum_Type = SnmpAdminString
_CirbhInfoAdjectSerialNum_Object = MibTableColumn
cirbhInfoAdjectSerialNum = _CirbhInfoAdjectSerialNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 8),
    _CirbhInfoAdjectSerialNum_Type()
)
cirbhInfoAdjectSerialNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoAdjectSerialNum.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoAdjectSerialNum.setDescription("This object provides the serial number of the adjacent device supporting the other side of this shorthaul. This object contains the same value as the corresponding entPhysicalSerialNum object on the adjacent device. The type of object like chassis or module is provided by the cirbhInfoAdjectVendorType object.")
_CirbhInfoAdjectVendorType_Type = AutonomousType
_CirbhInfoAdjectVendorType_Object = MibTableColumn
cirbhInfoAdjectVendorType = _CirbhInfoAdjectVendorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 9),
    _CirbhInfoAdjectVendorType_Type()
)
cirbhInfoAdjectVendorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoAdjectVendorType.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoAdjectVendorType.setDescription("This object provides the vendor type of the adjacent device supporting other end of this shorthaul. This objectcontains the same value as the corresponding entPhysicalVendorType object on the adjacent device.")
_CirbhInfoBackhaulRxIfIndex_Type = InterfaceIndexOrZero
_CirbhInfoBackhaulRxIfIndex_Object = MibTableColumn
cirbhInfoBackhaulRxIfIndex = _CirbhInfoBackhaulRxIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 10),
    _CirbhInfoBackhaulRxIfIndex_Type()
)
cirbhInfoBackhaulRxIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoBackhaulRxIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoBackhaulRxIfIndex.setDescription("This object provides the ifIndex of the interface used to receive traffic from destination.")
_CirbhInfoBackhaulTxIfIndex_Type = InterfaceIndexOrZero
_CirbhInfoBackhaulTxIfIndex_Object = MibTableColumn
cirbhInfoBackhaulTxIfIndex = _CirbhInfoBackhaulTxIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 11),
    _CirbhInfoBackhaulTxIfIndex_Type()
)
cirbhInfoBackhaulTxIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoBackhaulTxIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoBackhaulTxIfIndex.setDescription("This object provides the ifIndex of the interface used to sent traffic to destination.")
_CirbhInfoShBulkLastIndex_Type = CirbhHistoryIndex
_CirbhInfoShBulkLastIndex_Object = MibTableColumn
cirbhInfoShBulkLastIndex = _CirbhInfoShBulkLastIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 12),
    _CirbhInfoShBulkLastIndex_Type()
)
cirbhInfoShBulkLastIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoShBulkLastIndex.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoShBulkLastIndex.setDescription("The latest value of the cirbhShortHaulBulkHistory object from the cirbhShortHaulBulkHistory table.")
_CirbhInfoOptimizeTraffic_Type = TruthValue
_CirbhInfoOptimizeTraffic_Object = MibTableColumn
cirbhInfoOptimizeTraffic = _CirbhInfoOptimizeTraffic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 1, 1, 1, 13),
    _CirbhInfoOptimizeTraffic_Type()
)
cirbhInfoOptimizeTraffic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhInfoOptimizeTraffic.setStatus("current")
if mibBuilder.loadTexts:
    cirbhInfoOptimizeTraffic.setDescription("This object indicate whether the traffic received and sent for this shorthaul interface is optimized.")
_CirbhShortHaulAlarmInfo_ObjectIdentity = ObjectIdentity
cirbhShortHaulAlarmInfo = _CirbhShortHaulAlarmInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2)
)
_CirbhGsmAlarmTable_Object = MibTable
cirbhGsmAlarmTable = _CirbhGsmAlarmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cirbhGsmAlarmTable.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmAlarmTable.setDescription("This table provides alarm information for GSM-Abis interfaces.")
_CirbhGsmAlarmTableEntry_Object = MibTableRow
cirbhGsmAlarmTableEntry = _CirbhGsmAlarmTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 1, 1)
)
cirbhGsmAlarmTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhGsmAlarmTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmAlarmTableEntry.setDescription("Each entry represents the set of alarms that apply to GSM interface.")
_CirbhGsmAlarmConnectState_Type = CirbhConnectGsmState
_CirbhGsmAlarmConnectState_Object = MibTableColumn
cirbhGsmAlarmConnectState = _CirbhGsmAlarmConnectState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 1, 1, 1),
    _CirbhGsmAlarmConnectState_Type()
)
cirbhGsmAlarmConnectState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmAlarmConnectState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmAlarmConnectState.setDescription("The state of the connection for GSM interface.")
_CirbhGsmAlarmLocalState_Type = CirbhAlarmState
_CirbhGsmAlarmLocalState_Object = MibTableColumn
cirbhGsmAlarmLocalState = _CirbhGsmAlarmLocalState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 1, 1, 2),
    _CirbhGsmAlarmLocalState_Type()
)
cirbhGsmAlarmLocalState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmAlarmLocalState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmAlarmLocalState.setDescription("The local alarm state.")
_CirbhGsmAlarmRemoteState_Type = CirbhAlarmState
_CirbhGsmAlarmRemoteState_Object = MibTableColumn
cirbhGsmAlarmRemoteState = _CirbhGsmAlarmRemoteState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 1, 1, 3),
    _CirbhGsmAlarmRemoteState_Type()
)
cirbhGsmAlarmRemoteState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmAlarmRemoteState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmAlarmRemoteState.setDescription("The remote alarm state.")
_CirbhGsmAlarmRedundancyState_Type = CirbhRedundancyState
_CirbhGsmAlarmRedundancyState_Object = MibTableColumn
cirbhGsmAlarmRedundancyState = _CirbhGsmAlarmRedundancyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 1, 1, 4),
    _CirbhGsmAlarmRedundancyState_Type()
)
cirbhGsmAlarmRedundancyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmAlarmRedundancyState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmAlarmRedundancyState.setDescription("The redundancy state of the interface")
_CirbhUmtsConnectionTable_Object = MibTable
cirbhUmtsConnectionTable = _CirbhUmtsConnectionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cirbhUmtsConnectionTable.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsConnectionTable.setDescription("This table provides information associated with UMTS connection between BTS and BSC.")
_CirbhUmtsConnectionTableEntry_Object = MibTableRow
cirbhUmtsConnectionTableEntry = _CirbhUmtsConnectionTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 2, 1)
)
cirbhUmtsConnectionTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhUmtsConnectionTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsConnectionTableEntry.setDescription("Each Entry represents the set of alarms that apply to UMTS interfaces.")
_CirbhUmtsConnectionState_Type = CirbhConnectUmtsState
_CirbhUmtsConnectionState_Object = MibTableColumn
cirbhUmtsConnectionState = _CirbhUmtsConnectionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 2, 1, 1),
    _CirbhUmtsConnectionState_Type()
)
cirbhUmtsConnectionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsConnectionState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsConnectionState.setDescription("The state of the connection between the UMTS interfaces.")
_CirbhUmtsConnectionRedundState_Type = CirbhRedundancyState
_CirbhUmtsConnectionRedundState_Object = MibTableColumn
cirbhUmtsConnectionRedundState = _CirbhUmtsConnectionRedundState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 2, 1, 2),
    _CirbhUmtsConnectionRedundState_Type()
)
cirbhUmtsConnectionRedundState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsConnectionRedundState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsConnectionRedundState.setDescription("The redundancy state of the interface.")
_CirbhUmtsConnectionRootIfIndex_Type = InterfaceIndexOrZero
_CirbhUmtsConnectionRootIfIndex_Object = MibTableColumn
cirbhUmtsConnectionRootIfIndex = _CirbhUmtsConnectionRootIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 2, 1, 3),
    _CirbhUmtsConnectionRootIfIndex_Type()
)
cirbhUmtsConnectionRootIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsConnectionRootIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsConnectionRootIfIndex.setDescription("The root interface used to transport and receive UMTS traffic as follows. ATM: ATM0/0.0-aal5 layer -> ATM0/0-atm layer. IMA ATM0/IMA0.1-aal5 layer -> ATM0/IMA0")
_CirbhUmtsAlarmTable_Object = MibTable
cirbhUmtsAlarmTable = _CirbhUmtsAlarmTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cirbhUmtsAlarmTable.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmTable.setDescription("This table provides information on alarm states for UMTS-ATM interfaces.")
_CirbhUmtsAlarmTableEntry_Object = MibTableRow
cirbhUmtsAlarmTableEntry = _CirbhUmtsAlarmTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 3, 1)
)
cirbhUmtsAlarmTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhUmtsAlarmTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmTableEntry.setDescription("Each entry provides information about the alarms for each ATM interface used to configure the shorthaul UMTS interface.")
_CirbhUmtsAlarmRxLocalState_Type = CirbhAlarmState
_CirbhUmtsAlarmRxLocalState_Object = MibTableColumn
cirbhUmtsAlarmRxLocalState = _CirbhUmtsAlarmRxLocalState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 3, 1, 1),
    _CirbhUmtsAlarmRxLocalState_Type()
)
cirbhUmtsAlarmRxLocalState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmRxLocalState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmRxLocalState.setDescription("The local receive alarm state.")
_CirbhUmtsAlarmRxRemoteState_Type = CirbhAlarmState
_CirbhUmtsAlarmRxRemoteState_Object = MibTableColumn
cirbhUmtsAlarmRxRemoteState = _CirbhUmtsAlarmRxRemoteState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 3, 1, 2),
    _CirbhUmtsAlarmRxRemoteState_Type()
)
cirbhUmtsAlarmRxRemoteState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmRxRemoteState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmRxRemoteState.setDescription("The remote receive alarm state.")
_CirbhUmtsAlarmTxLocalState_Type = CirbhAlarmState
_CirbhUmtsAlarmTxLocalState_Object = MibTableColumn
cirbhUmtsAlarmTxLocalState = _CirbhUmtsAlarmTxLocalState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 3, 1, 3),
    _CirbhUmtsAlarmTxLocalState_Type()
)
cirbhUmtsAlarmTxLocalState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmTxLocalState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmTxLocalState.setDescription("The local transmit alarm state.")
_CirbhUmtsAlarmTxRemoteState_Type = CirbhAlarmState
_CirbhUmtsAlarmTxRemoteState_Object = MibTableColumn
cirbhUmtsAlarmTxRemoteState = _CirbhUmtsAlarmTxRemoteState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 2, 3, 1, 4),
    _CirbhUmtsAlarmTxRemoteState_Type()
)
cirbhUmtsAlarmTxRemoteState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmTxRemoteState.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmTxRemoteState.setDescription("The remote transmit alarm state.")
_CirbhShortHaulStats_ObjectIdentity = ObjectIdentity
cirbhShortHaulStats = _CirbhShortHaulStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3)
)
_CirbhStatsTable_Object = MibTable
cirbhStatsTable = _CirbhStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cirbhStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cirbhStatsTable.setDescription("This table provides measurements on bytes and packets sent or received on a per interface basis. It is important to note that this table shares the same index with the cirbhInfoTable table the ifIndex can be used to associate information from both tables.")
_CirbhStatsTableEntry_Object = MibTableRow
cirbhStatsTableEntry = _CirbhStatsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 1, 1)
)
cirbhStatsTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhStatsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cirbhStatsTableEntry.setDescription("This entry provides measurements on shorthaul interfaces to allow compression efficency to be calculated.")
_CirbhStatsRcvdSamples_Type = Counter32
_CirbhStatsRcvdSamples_Object = MibTableColumn
cirbhStatsRcvdSamples = _CirbhStatsRcvdSamples_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 1, 1, 1),
    _CirbhStatsRcvdSamples_Type()
)
cirbhStatsRcvdSamples.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsRcvdSamples.setStatus("current")
if mibBuilder.loadTexts:
    cirbhStatsRcvdSamples.setDescription("For GSM-Abis interfaces, the count of samples received on interface. For UMTS interfaces, the number of packets received on interface.")
_CirbhStatsSentSamples_Type = Counter32
_CirbhStatsSentSamples_Object = MibTableColumn
cirbhStatsSentSamples = _CirbhStatsSentSamples_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 1, 1, 2),
    _CirbhStatsSentSamples_Type()
)
cirbhStatsSentSamples.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsSentSamples.setStatus("current")
if mibBuilder.loadTexts:
    cirbhStatsSentSamples.setDescription("For GSM-Abis interfaces, the count of samples sent on interface. For UMTS interfaces, the number of packets sent on this interface.")
_CirbhStatsRcvdBackHaulPackets_Type = Counter32
_CirbhStatsRcvdBackHaulPackets_Object = MibTableColumn
cirbhStatsRcvdBackHaulPackets = _CirbhStatsRcvdBackHaulPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 1, 1, 3),
    _CirbhStatsRcvdBackHaulPackets_Type()
)
cirbhStatsRcvdBackHaulPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsRcvdBackHaulPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhStatsRcvdBackHaulPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhStatsRcvdBackHaulPackets.setDescription("The count of packets received from backhaul that contained data for this interface.")
_CirbhStatsSentBackHaulPackets_Type = Counter32
_CirbhStatsSentBackHaulPackets_Object = MibTableColumn
cirbhStatsSentBackHaulPackets = _CirbhStatsSentBackHaulPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 1, 1, 4),
    _CirbhStatsSentBackHaulPackets_Type()
)
cirbhStatsSentBackHaulPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsSentBackHaulPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhStatsSentBackHaulPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhStatsSentBackHaulPackets.setDescription("The count of packets transmitted on backhaul that contained data from this interface.")
_CirbhStatsRcvdBackHaulBytes_Type = Counter32
_CirbhStatsRcvdBackHaulBytes_Object = MibTableColumn
cirbhStatsRcvdBackHaulBytes = _CirbhStatsRcvdBackHaulBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 1, 1, 5),
    _CirbhStatsRcvdBackHaulBytes_Type()
)
cirbhStatsRcvdBackHaulBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsRcvdBackHaulBytes.setStatus("current")
if mibBuilder.loadTexts:
    cirbhStatsRcvdBackHaulBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cirbhStatsRcvdBackHaulBytes.setDescription("The count of bytes received from backhaul that contained data for this interface.")
_CirbhStatsSentBackHaulBytes_Type = Counter32
_CirbhStatsSentBackHaulBytes_Object = MibTableColumn
cirbhStatsSentBackHaulBytes = _CirbhStatsSentBackHaulBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 1, 1, 6),
    _CirbhStatsSentBackHaulBytes_Type()
)
cirbhStatsSentBackHaulBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsSentBackHaulBytes.setStatus("current")
if mibBuilder.loadTexts:
    cirbhStatsSentBackHaulBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cirbhStatsSentBackHaulBytes.setDescription("The count of bytes transmitted on backhaul that contained data from this interface.")
_CirbhErrorsTable_Object = MibTable
cirbhErrorsTable = _CirbhErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cirbhErrorsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsTable.setDescription("This table provides information on the errors that can be encountered during the compression and decompression of UMTS and GSM-Abis traffic. UMTS ------------------- | GSM Links -------- --------------| | IP based Multi-link(backhaul) --------------| |----------------------------- --------------| |----------------------------- --------")
_CirbhErrorsTableEntry_Object = MibTableRow
cirbhErrorsTableEntry = _CirbhErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1)
)
cirbhErrorsTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhErrorsTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsTableEntry.setDescription("Each entry provides account of various types of errors encountered on GSM and UMTS interfaces.")
_CirbhErrorsBhPeerNotReadyDrops_Type = Counter32
_CirbhErrorsBhPeerNotReadyDrops_Object = MibTableColumn
cirbhErrorsBhPeerNotReadyDrops = _CirbhErrorsBhPeerNotReadyDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 1),
    _CirbhErrorsBhPeerNotReadyDrops_Type()
)
cirbhErrorsBhPeerNotReadyDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhPeerNotReadyDrops.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhPeerNotReadyDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhPeerNotReadyDrops.setDescription("The count of packets dropped on backhaul because peer was not ready.")
_CirbhErrorsBhPeerNotActiveDrops_Type = Counter32
_CirbhErrorsBhPeerNotActiveDrops_Object = MibTableColumn
cirbhErrorsBhPeerNotActiveDrops = _CirbhErrorsBhPeerNotActiveDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 2),
    _CirbhErrorsBhPeerNotActiveDrops_Type()
)
cirbhErrorsBhPeerNotActiveDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhPeerNotActiveDrops.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhPeerNotActiveDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhPeerNotActiveDrops.setDescription("The count of packets dropped on backhaul because peer was reachable but not in active state.")
_CirbhErrorsBhInvalidPackets_Type = Counter32
_CirbhErrorsBhInvalidPackets_Object = MibTableColumn
cirbhErrorsBhInvalidPackets = _CirbhErrorsBhInvalidPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 3),
    _CirbhErrorsBhInvalidPackets_Type()
)
cirbhErrorsBhInvalidPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhInvalidPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhInvalidPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhInvalidPackets.setDescription("The number of backhaul packets that were received and dropped because they contained invalid information.")
_CirbhErrorsBhLostRcvdPackets_Type = Counter32
_CirbhErrorsBhLostRcvdPackets_Object = MibTableColumn
cirbhErrorsBhLostRcvdPackets = _CirbhErrorsBhLostRcvdPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 4),
    _CirbhErrorsBhLostRcvdPackets_Type()
)
cirbhErrorsBhLostRcvdPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhLostRcvdPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhLostRcvdPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhLostRcvdPackets.setDescription("The number of backhaul packets expected to be received but never arrived.")
_CirbhErrorsBhLostSentPackets_Type = Counter32
_CirbhErrorsBhLostSentPackets_Object = MibTableColumn
cirbhErrorsBhLostSentPackets = _CirbhErrorsBhLostSentPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 5),
    _CirbhErrorsBhLostSentPackets_Type()
)
cirbhErrorsBhLostSentPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhLostSentPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhLostSentPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhLostSentPackets.setDescription("The number of backhaul packets sent but never were received by peer.")
_CirbhErrorsBhMissedPackets_Type = Counter32
_CirbhErrorsBhMissedPackets_Object = MibTableColumn
cirbhErrorsBhMissedPackets = _CirbhErrorsBhMissedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 6),
    _CirbhErrorsBhMissedPackets_Type()
)
cirbhErrorsBhMissedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedPackets.setDescription("The value of this object is the sum total of the values of the corresponding instances of the following objects: cirbhErrorsBhMissedLatePackets cirbhErrorsBhMissedLostPackets cirbhErrorsBhMissedNoMemPackets cirbhErrorsBhMissedResetPackets")
_CirbhErrorsBhMissedLatePackets_Type = Counter32
_CirbhErrorsBhMissedLatePackets_Object = MibTableColumn
cirbhErrorsBhMissedLatePackets = _CirbhErrorsBhMissedLatePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 7),
    _CirbhErrorsBhMissedLatePackets_Type()
)
cirbhErrorsBhMissedLatePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedLatePackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedLatePackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedLatePackets.setDescription("The number of packets missed on backhaul because they arrived past the allowed time frame.")
_CirbhErrorsBhMissedLostPackets_Type = Counter32
_CirbhErrorsBhMissedLostPackets_Object = MibTableColumn
cirbhErrorsBhMissedLostPackets = _CirbhErrorsBhMissedLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 8),
    _CirbhErrorsBhMissedLostPackets_Type()
)
cirbhErrorsBhMissedLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedLostPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedLostPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedLostPackets.setDescription("The number of packets missed on backhaul because they were lost on backhaul.")
_CirbhErrorsBhMissedNoMemPackets_Type = Counter32
_CirbhErrorsBhMissedNoMemPackets_Object = MibTableColumn
cirbhErrorsBhMissedNoMemPackets = _CirbhErrorsBhMissedNoMemPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 9),
    _CirbhErrorsBhMissedNoMemPackets_Type()
)
cirbhErrorsBhMissedNoMemPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedNoMemPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedNoMemPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedNoMemPackets.setDescription("The number of packets missed on backhaul for lack of available memory to allocate packet.")
_CirbhErrorsBhMissedResetPackets_Type = Counter32
_CirbhErrorsBhMissedResetPackets_Object = MibTableColumn
cirbhErrorsBhMissedResetPackets = _CirbhErrorsBhMissedResetPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 10),
    _CirbhErrorsBhMissedResetPackets_Type()
)
cirbhErrorsBhMissedResetPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedResetPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedResetPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhErrorsBhMissedResetPackets.setDescription("The number of packets missed on backhaul because the of a reset event.")
_CirbhErrorsDecompFailures_Type = Counter32
_CirbhErrorsDecompFailures_Object = MibTableColumn
cirbhErrorsDecompFailures = _CirbhErrorsDecompFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 11),
    _CirbhErrorsDecompFailures_Type()
)
cirbhErrorsDecompFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsDecompFailures.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsDecompFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhErrorsDecompFailures.setDescription("The number of times information contained in packet could not be decompressed.")
_CirbhErrorsCompFailures_Type = Counter32
_CirbhErrorsCompFailures_Object = MibTableColumn
cirbhErrorsCompFailures = _CirbhErrorsCompFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 12),
    _CirbhErrorsCompFailures_Type()
)
cirbhErrorsCompFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsCompFailures.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsCompFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhErrorsCompFailures.setDescription("The number of times the information contained in the packet could not be compressed. This counter is incremented for all types of compression errors.")
_CirbhErrorsCompNoPacketFailures_Type = Counter32
_CirbhErrorsCompNoPacketFailures_Object = MibTableColumn
cirbhErrorsCompNoPacketFailures = _CirbhErrorsCompNoPacketFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 13),
    _CirbhErrorsCompNoPacketFailures_Type()
)
cirbhErrorsCompNoPacketFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsCompNoPacketFailures.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsCompNoPacketFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhErrorsCompNoPacketFailures.setDescription("The number of times compression failed because packet was unavailable.")
_CirbhErrorsCompNoIntFailures_Type = Counter32
_CirbhErrorsCompNoIntFailures_Object = MibTableColumn
cirbhErrorsCompNoIntFailures = _CirbhErrorsCompNoIntFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 14),
    _CirbhErrorsCompNoIntFailures_Type()
)
cirbhErrorsCompNoIntFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsCompNoIntFailures.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsCompNoIntFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhErrorsCompNoIntFailures.setDescription("The number of times compression failed because route to peer was not available.")
_CirbhErrorsCompIntDownFailures_Type = Counter32
_CirbhErrorsCompIntDownFailures_Object = MibTableColumn
cirbhErrorsCompIntDownFailures = _CirbhErrorsCompIntDownFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 15),
    _CirbhErrorsCompIntDownFailures_Type()
)
cirbhErrorsCompIntDownFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsCompIntDownFailures.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsCompIntDownFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhErrorsCompIntDownFailures.setDescription("The number of times compression failed because interface was down.")
_CirbhErrorsCompEncapFailures_Type = Counter32
_CirbhErrorsCompEncapFailures_Object = MibTableColumn
cirbhErrorsCompEncapFailures = _CirbhErrorsCompEncapFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 16),
    _CirbhErrorsCompEncapFailures_Type()
)
cirbhErrorsCompEncapFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsCompEncapFailures.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsCompEncapFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhErrorsCompEncapFailures.setDescription("The number of times compression failed because of encapsulation errors.")
_CirbhErrorsCompQosDrops_Type = Counter32
_CirbhErrorsCompQosDrops_Object = MibTableColumn
cirbhErrorsCompQosDrops = _CirbhErrorsCompQosDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 2, 1, 17),
    _CirbhErrorsCompQosDrops_Type()
)
cirbhErrorsCompQosDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhErrorsCompQosDrops.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhErrorsCompQosDrops.setUnits("drops")
if mibBuilder.loadTexts:
    cirbhErrorsCompQosDrops.setDescription("The number of times compression failed because of quality of service errors or traffic load.")
_CirbhShortHaulHistoryTable_Object = MibTable
cirbhShortHaulHistoryTable = _CirbhShortHaulHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cirbhShortHaulHistoryTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulHistoryTable.setDescription("This table provides historical information on the amount of backhaul traffic contributed by each interface.")
_CirbhShortHaulHistoryTableEntry_Object = MibTableRow
cirbhShortHaulHistoryTableEntry = _CirbhShortHaulHistoryTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3, 1)
)
cirbhShortHaulHistoryTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulHistory"),
)
if mibBuilder.loadTexts:
    cirbhShortHaulHistoryTableEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulHistoryTableEntry.setDescription("Each entry represents the average traffic for last second. Each entry provides information on traffic rates for raw and compressed data.")
_CirbhShortHaulHistory_Type = CirbhHistoryIndex
_CirbhShortHaulHistory_Object = MibTableColumn
cirbhShortHaulHistory = _CirbhShortHaulHistory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3, 1, 1),
    _CirbhShortHaulHistory_Type()
)
cirbhShortHaulHistory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhShortHaulHistory.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulHistory.setDescription("An index used to access history of cirbhShortHaulHistoryTable objects.")
_CirbhShortHaulRcvdRate_Type = CirbhRawInterfaceRate
_CirbhShortHaulRcvdRate_Object = MibTableColumn
cirbhShortHaulRcvdRate = _CirbhShortHaulRcvdRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3, 1, 2),
    _CirbhShortHaulRcvdRate_Type()
)
cirbhShortHaulRcvdRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulRcvdRate.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulRcvdRate.setUnits("bytes/second")
if mibBuilder.loadTexts:
    cirbhShortHaulRcvdRate.setDescription("The rate of traffic received from this interface to be sent on backhaul prior to compression.")
_CirbhShortHaulSentRate_Type = CirbhRawInterfaceRate
_CirbhShortHaulSentRate_Object = MibTableColumn
cirbhShortHaulSentRate = _CirbhShortHaulSentRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3, 1, 3),
    _CirbhShortHaulSentRate_Type()
)
cirbhShortHaulSentRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulSentRate.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulSentRate.setUnits("bytes/second")
if mibBuilder.loadTexts:
    cirbhShortHaulSentRate.setDescription("The rate of traffic sent out from this interface after traffic was decompressed.")
_CirbhShortHaulRcvdCompressRate_Type = CirbhCommpressInterfaceRate
_CirbhShortHaulRcvdCompressRate_Object = MibTableColumn
cirbhShortHaulRcvdCompressRate = _CirbhShortHaulRcvdCompressRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3, 1, 4),
    _CirbhShortHaulRcvdCompressRate_Type()
)
cirbhShortHaulRcvdCompressRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulRcvdCompressRate.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulRcvdCompressRate.setUnits("bytes/second")
if mibBuilder.loadTexts:
    cirbhShortHaulRcvdCompressRate.setDescription("The rate of traffic received into this interface to be sent on backhaul after compression.")
_CirbhShortHaulSentCompressRate_Type = CirbhCommpressInterfaceRate
_CirbhShortHaulSentCompressRate_Object = MibTableColumn
cirbhShortHaulSentCompressRate = _CirbhShortHaulSentCompressRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3, 1, 5),
    _CirbhShortHaulSentCompressRate_Type()
)
cirbhShortHaulSentCompressRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulSentCompressRate.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulSentCompressRate.setUnits("bytes/second")
if mibBuilder.loadTexts:
    cirbhShortHaulSentCompressRate.setDescription("The rate of traffic received from backhaul and prior to decompression.")
_CirbhShortHaulTimeStamp_Type = TimeStamp
_CirbhShortHaulTimeStamp_Object = MibTableColumn
cirbhShortHaulTimeStamp = _CirbhShortHaulTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3, 1, 6),
    _CirbhShortHaulTimeStamp_Type()
)
cirbhShortHaulTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulTimeStamp.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulTimeStamp.setDescription("Time when sample was collected.")
_CirbhShortHaulRcvdUtilization_Type = CirbhShortHaulUtilization
_CirbhShortHaulRcvdUtilization_Object = MibTableColumn
cirbhShortHaulRcvdUtilization = _CirbhShortHaulRcvdUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3, 1, 7),
    _CirbhShortHaulRcvdUtilization_Type()
)
cirbhShortHaulRcvdUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulRcvdUtilization.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulRcvdUtilization.setUnits("percent of DS load")
if mibBuilder.loadTexts:
    cirbhShortHaulRcvdUtilization.setDescription("Amount of traffic that was receive from backhaul before decompression express as load on E1 or T1.")
_CirbhShortHaulSentUtilization_Type = CirbhShortHaulUtilization
_CirbhShortHaulSentUtilization_Object = MibTableColumn
cirbhShortHaulSentUtilization = _CirbhShortHaulSentUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 3, 1, 8),
    _CirbhShortHaulSentUtilization_Type()
)
cirbhShortHaulSentUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulSentUtilization.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhShortHaulSentUtilization.setUnits("percent of DS load")
if mibBuilder.loadTexts:
    cirbhShortHaulSentUtilization.setDescription("Amount of traffic that was send on after compression express as load on E1 or T1.")
_CirbhCongestionTable_Object = MibTable
cirbhCongestionTable = _CirbhCongestionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cirbhCongestionTable.setStatus("current")
if mibBuilder.loadTexts:
    cirbhCongestionTable.setDescription("This table provides information on congestion mechanism for shorthaul interfaces.")
_CirbhCongestionTableEntry_Object = MibTableRow
cirbhCongestionTableEntry = _CirbhCongestionTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 4, 1)
)
cirbhCongestionTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhCongestionTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cirbhCongestionTableEntry.setDescription("Each entry represents single shorthaul interface.")
_CirbhCongestionEnabled_Type = TruthValue
_CirbhCongestionEnabled_Object = MibTableColumn
cirbhCongestionEnabled = _CirbhCongestionEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 4, 1, 1),
    _CirbhCongestionEnabled_Type()
)
cirbhCongestionEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhCongestionEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cirbhCongestionEnabled.setDescription("This object indicates congestion mechanisms have been enabled for shorthaul interface.")
_CirbhCongestionDrops_Type = Counter32
_CirbhCongestionDrops_Object = MibTableColumn
cirbhCongestionDrops = _CirbhCongestionDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 4, 1, 2),
    _CirbhCongestionDrops_Type()
)
cirbhCongestionDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhCongestionDrops.setStatus("current")
if mibBuilder.loadTexts:
    cirbhCongestionDrops.setDescription("This object provide the number packets or cells that were dropped due to congestion. When the cirbhInfoProtocol is 'gsmAbis' object indicates the number of packets dropped. When the cirbhInfoProtocol is 'umtsIub' object indicates the number of cells dropped.")
_CirbhCongestionDroppedBytes_Type = Counter32
_CirbhCongestionDroppedBytes_Object = MibTableColumn
cirbhCongestionDroppedBytes = _CirbhCongestionDroppedBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 4, 1, 3),
    _CirbhCongestionDroppedBytes_Type()
)
cirbhCongestionDroppedBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhCongestionDroppedBytes.setStatus("current")
if mibBuilder.loadTexts:
    cirbhCongestionDroppedBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cirbhCongestionDroppedBytes.setDescription("The number of bytes dropped due to congestion control mechanisms.")
_CirbhCongestionEvents_Type = Counter32
_CirbhCongestionEvents_Object = MibTableColumn
cirbhCongestionEvents = _CirbhCongestionEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 4, 1, 4),
    _CirbhCongestionEvents_Type()
)
cirbhCongestionEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhCongestionEvents.setStatus("current")
if mibBuilder.loadTexts:
    cirbhCongestionEvents.setUnits("occurences")
if mibBuilder.loadTexts:
    cirbhCongestionEvents.setDescription("The number of times congestion mechanism was engaged.")
_CirbhCongestionActive_Type = TruthValue
_CirbhCongestionActive_Object = MibTableColumn
cirbhCongestionActive = _CirbhCongestionActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 4, 1, 5),
    _CirbhCongestionActive_Type()
)
cirbhCongestionActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhCongestionActive.setStatus("current")
if mibBuilder.loadTexts:
    cirbhCongestionActive.setDescription("This object indicates whether congestion mechanism is active.")
_CirbhCongestionDuration_Type = Counter32
_CirbhCongestionDuration_Object = MibTableColumn
cirbhCongestionDuration = _CirbhCongestionDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 4, 1, 6),
    _CirbhCongestionDuration_Type()
)
cirbhCongestionDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhCongestionDuration.setStatus("current")
if mibBuilder.loadTexts:
    cirbhCongestionDuration.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhCongestionDuration.setDescription("This object provides number of seconds interface was congested.")
_CirbhGsmErrorsTable_Object = MibTable
cirbhGsmErrorsTable = _CirbhGsmErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5)
)
if mibBuilder.loadTexts:
    cirbhGsmErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTable.setDescription("This table provides information on the errors that can be encountered during the compression and decompression of GSM-Abis traffic.")
_CirbhGsmErrorsTableEntry_Object = MibTableRow
cirbhGsmErrorsTableEntry = _CirbhGsmErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1)
)
cirbhGsmErrorsTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhGsmErrorsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTableEntry.setDescription("Each entry represents single shorthaul interface.")
_CirbhGsmErrorsPeerNotReadyDrops_Type = Counter32
_CirbhGsmErrorsPeerNotReadyDrops_Object = MibTableColumn
cirbhGsmErrorsPeerNotReadyDrops = _CirbhGsmErrorsPeerNotReadyDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 1),
    _CirbhGsmErrorsPeerNotReadyDrops_Type()
)
cirbhGsmErrorsPeerNotReadyDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsPeerNotReadyDrops.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsPeerNotReadyDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsPeerNotReadyDrops.setDescription("The count of packets dropped on backhaul because peer was not ready.")
_CirbhGsmErrorsPeerNotActiveDrops_Type = Counter32
_CirbhGsmErrorsPeerNotActiveDrops_Object = MibTableColumn
cirbhGsmErrorsPeerNotActiveDrops = _CirbhGsmErrorsPeerNotActiveDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 2),
    _CirbhGsmErrorsPeerNotActiveDrops_Type()
)
cirbhGsmErrorsPeerNotActiveDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsPeerNotActiveDrops.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsPeerNotActiveDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsPeerNotActiveDrops.setDescription("The count of packets dropped on backhaul because peer was reachable but not in active state.")
_CirbhGsmErrorsInvalidPackets_Type = Counter32
_CirbhGsmErrorsInvalidPackets_Object = MibTableColumn
cirbhGsmErrorsInvalidPackets = _CirbhGsmErrorsInvalidPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 3),
    _CirbhGsmErrorsInvalidPackets_Type()
)
cirbhGsmErrorsInvalidPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsInvalidPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsInvalidPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsInvalidPackets.setDescription("The number of backhaul packets that were received and dropped because they contained invalid information.")
_CirbhGsmErrorsLostRcvdPackets_Type = Counter32
_CirbhGsmErrorsLostRcvdPackets_Object = MibTableColumn
cirbhGsmErrorsLostRcvdPackets = _CirbhGsmErrorsLostRcvdPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 4),
    _CirbhGsmErrorsLostRcvdPackets_Type()
)
cirbhGsmErrorsLostRcvdPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsLostRcvdPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsLostRcvdPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsLostRcvdPackets.setDescription("The number of backhaul packets expected to be received but never arrived.")
_CirbhGsmErrorsLostSentPackets_Type = Counter32
_CirbhGsmErrorsLostSentPackets_Object = MibTableColumn
cirbhGsmErrorsLostSentPackets = _CirbhGsmErrorsLostSentPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 5),
    _CirbhGsmErrorsLostSentPackets_Type()
)
cirbhGsmErrorsLostSentPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsLostSentPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsLostSentPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsLostSentPackets.setDescription("The number of backhaul packets sent but never were received by peer.")
_CirbhGsmErrorsMissedPackets_Type = Counter32
_CirbhGsmErrorsMissedPackets_Object = MibTableColumn
cirbhGsmErrorsMissedPackets = _CirbhGsmErrorsMissedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 6),
    _CirbhGsmErrorsMissedPackets_Type()
)
cirbhGsmErrorsMissedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedPackets.setDescription("The value of this object is the sum total of the values of the corresponding instances of the following objects: cirbhGsmErrorsMissedLatePackets cirbhGsmErrorsMissedLostPackets cirbhGsmErrorsMissedNoMemPackets cirbhGsmErrorsMissedResetPackets")
_CirbhGsmErrorsMissedLatePackets_Type = Counter32
_CirbhGsmErrorsMissedLatePackets_Object = MibTableColumn
cirbhGsmErrorsMissedLatePackets = _CirbhGsmErrorsMissedLatePackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 7),
    _CirbhGsmErrorsMissedLatePackets_Type()
)
cirbhGsmErrorsMissedLatePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedLatePackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedLatePackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedLatePackets.setDescription("The number of packets missed on backhaul because they arrived past the allowed time frame.")
_CirbhGsmErrorsMissedLostPackets_Type = Counter32
_CirbhGsmErrorsMissedLostPackets_Object = MibTableColumn
cirbhGsmErrorsMissedLostPackets = _CirbhGsmErrorsMissedLostPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 8),
    _CirbhGsmErrorsMissedLostPackets_Type()
)
cirbhGsmErrorsMissedLostPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedLostPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedLostPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedLostPackets.setDescription("The number of packets missed on backhaul because they were lost on backhaul.")
_CirbhGsmErrorsMissedNoMemPackets_Type = Counter32
_CirbhGsmErrorsMissedNoMemPackets_Object = MibTableColumn
cirbhGsmErrorsMissedNoMemPackets = _CirbhGsmErrorsMissedNoMemPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 9),
    _CirbhGsmErrorsMissedNoMemPackets_Type()
)
cirbhGsmErrorsMissedNoMemPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedNoMemPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedNoMemPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedNoMemPackets.setDescription("The number of packets missed on backhaul for lack of available memory to allocate packet.")
_CirbhGsmErrorsMissedResetPackets_Type = Counter32
_CirbhGsmErrorsMissedResetPackets_Object = MibTableColumn
cirbhGsmErrorsMissedResetPackets = _CirbhGsmErrorsMissedResetPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 10),
    _CirbhGsmErrorsMissedResetPackets_Type()
)
cirbhGsmErrorsMissedResetPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedResetPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedResetPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsMissedResetPackets.setDescription("The number of packets missed on backhaul because the of a reset event.")
_CirbhGsmErrorsDecompFailures_Type = Counter32
_CirbhGsmErrorsDecompFailures_Object = MibTableColumn
cirbhGsmErrorsDecompFailures = _CirbhGsmErrorsDecompFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 11),
    _CirbhGsmErrorsDecompFailures_Type()
)
cirbhGsmErrorsDecompFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsDecompFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsDecompFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhGsmErrorsDecompFailures.setDescription("The number of times information contained in packet could not be decompressed.")
_CirbhGsmErrorsCompFailures_Type = Counter32
_CirbhGsmErrorsCompFailures_Object = MibTableColumn
cirbhGsmErrorsCompFailures = _CirbhGsmErrorsCompFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 12),
    _CirbhGsmErrorsCompFailures_Type()
)
cirbhGsmErrorsCompFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompFailures.setDescription("The number of times the information contained in the packet could not be compressed.")
_CirbhGsmErrorsCompNoPacketFailures_Type = Counter32
_CirbhGsmErrorsCompNoPacketFailures_Object = MibTableColumn
cirbhGsmErrorsCompNoPacketFailures = _CirbhGsmErrorsCompNoPacketFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 13),
    _CirbhGsmErrorsCompNoPacketFailures_Type()
)
cirbhGsmErrorsCompNoPacketFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompNoPacketFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompNoPacketFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompNoPacketFailures.setDescription("The number of times compression failed because packet was unavailable.")
_CirbhGsmErrorsCompNoIntFailures_Type = Counter32
_CirbhGsmErrorsCompNoIntFailures_Object = MibTableColumn
cirbhGsmErrorsCompNoIntFailures = _CirbhGsmErrorsCompNoIntFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 14),
    _CirbhGsmErrorsCompNoIntFailures_Type()
)
cirbhGsmErrorsCompNoIntFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompNoIntFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompNoIntFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompNoIntFailures.setDescription("The number of times compression failed because route to peer was not available.")
_CirbhGsmErrorsCompIntDownFailures_Type = Counter32
_CirbhGsmErrorsCompIntDownFailures_Object = MibTableColumn
cirbhGsmErrorsCompIntDownFailures = _CirbhGsmErrorsCompIntDownFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 15),
    _CirbhGsmErrorsCompIntDownFailures_Type()
)
cirbhGsmErrorsCompIntDownFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompIntDownFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompIntDownFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompIntDownFailures.setDescription("The number of times compression failed because interface was down.")
_CirbhGsmErrorsCompEncapFailures_Type = Counter32
_CirbhGsmErrorsCompEncapFailures_Object = MibTableColumn
cirbhGsmErrorsCompEncapFailures = _CirbhGsmErrorsCompEncapFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 16),
    _CirbhGsmErrorsCompEncapFailures_Type()
)
cirbhGsmErrorsCompEncapFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompEncapFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompEncapFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompEncapFailures.setDescription("The number of times compression failed because of encapsulation errors.")
_CirbhGsmErrorsCompQosDrops_Type = Counter32
_CirbhGsmErrorsCompQosDrops_Object = MibTableColumn
cirbhGsmErrorsCompQosDrops = _CirbhGsmErrorsCompQosDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 17),
    _CirbhGsmErrorsCompQosDrops_Type()
)
cirbhGsmErrorsCompQosDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompQosDrops.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompQosDrops.setUnits("drops")
if mibBuilder.loadTexts:
    cirbhGsmErrorsCompQosDrops.setDescription("The number of times compression failed because of quality of service errors or traffic load.")
_CirbhGsmErrorsFastSendFailures_Type = Counter32
_CirbhGsmErrorsFastSendFailures_Object = MibTableColumn
cirbhGsmErrorsFastSendFailures = _CirbhGsmErrorsFastSendFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 18),
    _CirbhGsmErrorsFastSendFailures_Type()
)
cirbhGsmErrorsFastSendFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsFastSendFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsFastSendFailures.setUnits("occurences")
if mibBuilder.loadTexts:
    cirbhGsmErrorsFastSendFailures.setDescription("Fast send failures.")
_CirbhGsmErrorsTxPacketFailures_Type = Counter32
_CirbhGsmErrorsTxPacketFailures_Object = MibTableColumn
cirbhGsmErrorsTxPacketFailures = _CirbhGsmErrorsTxPacketFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 19),
    _CirbhGsmErrorsTxPacketFailures_Type()
)
cirbhGsmErrorsTxPacketFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTxPacketFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTxPacketFailures.setUnits("occurences")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTxPacketFailures.setDescription("Unable to transmit GSM packet.")
_CirbhGsmErrorsTxNoBuffers_Type = Counter32
_CirbhGsmErrorsTxNoBuffers_Object = MibTableColumn
cirbhGsmErrorsTxNoBuffers = _CirbhGsmErrorsTxNoBuffers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 20),
    _CirbhGsmErrorsTxNoBuffers_Type()
)
cirbhGsmErrorsTxNoBuffers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTxNoBuffers.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTxNoBuffers.setUnits("occurences")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTxNoBuffers.setDescription("Unable to allocate buffer for transmission.")
_CirbhGsmErrorsTxResets_Type = Counter32
_CirbhGsmErrorsTxResets_Object = MibTableColumn
cirbhGsmErrorsTxResets = _CirbhGsmErrorsTxResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 21),
    _CirbhGsmErrorsTxResets_Type()
)
cirbhGsmErrorsTxResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTxResets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTxResets.setUnits("occurences")
if mibBuilder.loadTexts:
    cirbhGsmErrorsTxResets.setDescription("Transmission interface resets.")
_CirbhGsmErrorsOverruns_Type = Counter32
_CirbhGsmErrorsOverruns_Object = MibTableColumn
cirbhGsmErrorsOverruns = _CirbhGsmErrorsOverruns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 22),
    _CirbhGsmErrorsOverruns_Type()
)
cirbhGsmErrorsOverruns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsOverruns.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsOverruns.setUnits("occurences")
if mibBuilder.loadTexts:
    cirbhGsmErrorsOverruns.setDescription("Packet was missed because backhaul jitter buffer was ran out of available space.")
_CirbhGsmErrorsInterruptFailures_Type = Counter32
_CirbhGsmErrorsInterruptFailures_Object = MibTableColumn
cirbhGsmErrorsInterruptFailures = _CirbhGsmErrorsInterruptFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 23),
    _CirbhGsmErrorsInterruptFailures_Type()
)
cirbhGsmErrorsInterruptFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsInterruptFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsInterruptFailures.setUnits("Failures")
if mibBuilder.loadTexts:
    cirbhGsmErrorsInterruptFailures.setDescription("Packet was lost because of interrupt failure.")
_CirbhGsmErrorsLateArrivals_Type = Counter32
_CirbhGsmErrorsLateArrivals_Object = MibTableColumn
cirbhGsmErrorsLateArrivals = _CirbhGsmErrorsLateArrivals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 24),
    _CirbhGsmErrorsLateArrivals_Type()
)
cirbhGsmErrorsLateArrivals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsLateArrivals.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsLateArrivals.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsLateArrivals.setDescription("Count of GSM packets that arrived later than the allowed time.")
_CirbhGsmErrorsEarlyArrivals_Type = Counter32
_CirbhGsmErrorsEarlyArrivals_Object = MibTableColumn
cirbhGsmErrorsEarlyArrivals = _CirbhGsmErrorsEarlyArrivals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 5, 1, 25),
    _CirbhGsmErrorsEarlyArrivals_Type()
)
cirbhGsmErrorsEarlyArrivals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhGsmErrorsEarlyArrivals.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmErrorsEarlyArrivals.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhGsmErrorsEarlyArrivals.setDescription("Count of GSM packets that arrived earlier than the allowed time.")
_CirbhUmtsErrorsTable_Object = MibTable
cirbhUmtsErrorsTable = _CirbhUmtsErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6)
)
if mibBuilder.loadTexts:
    cirbhUmtsErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsTable.setDescription("This table provides information on the errors that can be encountered during the compression and decompression of UMTS-Iub traffic.")
_CirbhUmtsErrorsTableEntry_Object = MibTableRow
cirbhUmtsErrorsTableEntry = _CirbhUmtsErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1)
)
cirbhUmtsErrorsTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhUmtsErrorsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsTableEntry.setDescription("Each entry represents single shorthaul interface.")
_CirbhUmtsErrorsPeerNotReadyDrops_Type = Counter32
_CirbhUmtsErrorsPeerNotReadyDrops_Object = MibTableColumn
cirbhUmtsErrorsPeerNotReadyDrops = _CirbhUmtsErrorsPeerNotReadyDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 1),
    _CirbhUmtsErrorsPeerNotReadyDrops_Type()
)
cirbhUmtsErrorsPeerNotReadyDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsPeerNotReadyDrops.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsPeerNotReadyDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsPeerNotReadyDrops.setDescription("The count of packets dropped on backhaul because peer was not ready.")
_CirbhUmtsErrorsInvalidPackets_Type = Counter32
_CirbhUmtsErrorsInvalidPackets_Object = MibTableColumn
cirbhUmtsErrorsInvalidPackets = _CirbhUmtsErrorsInvalidPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 2),
    _CirbhUmtsErrorsInvalidPackets_Type()
)
cirbhUmtsErrorsInvalidPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsInvalidPackets.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsInvalidPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsInvalidPackets.setDescription("The number of backhaul packets that were received and dropped because they contained invalid information.")
_CirbhUmtsErrorsDecompFailures_Type = Counter32
_CirbhUmtsErrorsDecompFailures_Object = MibTableColumn
cirbhUmtsErrorsDecompFailures = _CirbhUmtsErrorsDecompFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 3),
    _CirbhUmtsErrorsDecompFailures_Type()
)
cirbhUmtsErrorsDecompFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsDecompFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsDecompFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsDecompFailures.setDescription("The number of times information contained in packet could not be decompressed.")
_CirbhUmtsErrorsCompFailures_Type = Counter32
_CirbhUmtsErrorsCompFailures_Object = MibTableColumn
cirbhUmtsErrorsCompFailures = _CirbhUmtsErrorsCompFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 4),
    _CirbhUmtsErrorsCompFailures_Type()
)
cirbhUmtsErrorsCompFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompFailures.setDescription("The number of times the information contained int the packet could not be compressed.")
_CirbhUmtsErrorsCompNoPacketFailures_Type = Counter32
_CirbhUmtsErrorsCompNoPacketFailures_Object = MibTableColumn
cirbhUmtsErrorsCompNoPacketFailures = _CirbhUmtsErrorsCompNoPacketFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 5),
    _CirbhUmtsErrorsCompNoPacketFailures_Type()
)
cirbhUmtsErrorsCompNoPacketFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompNoPacketFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompNoPacketFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompNoPacketFailures.setDescription("The number of times compression failed because packet was unavailable.")
_CirbhUmtsErrorsCompNoIntFailures_Type = Counter32
_CirbhUmtsErrorsCompNoIntFailures_Object = MibTableColumn
cirbhUmtsErrorsCompNoIntFailures = _CirbhUmtsErrorsCompNoIntFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 6),
    _CirbhUmtsErrorsCompNoIntFailures_Type()
)
cirbhUmtsErrorsCompNoIntFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompNoIntFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompNoIntFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompNoIntFailures.setDescription("The number of times compression failed because route to peer was not available.")
_CirbhUmtsErrorsCompIntDownFailures_Type = Counter32
_CirbhUmtsErrorsCompIntDownFailures_Object = MibTableColumn
cirbhUmtsErrorsCompIntDownFailures = _CirbhUmtsErrorsCompIntDownFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 7),
    _CirbhUmtsErrorsCompIntDownFailures_Type()
)
cirbhUmtsErrorsCompIntDownFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompIntDownFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompIntDownFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompIntDownFailures.setDescription("The number of times compression failed because interface was down.")
_CirbhUmtsErrorsCompEncapFailures_Type = Counter32
_CirbhUmtsErrorsCompEncapFailures_Object = MibTableColumn
cirbhUmtsErrorsCompEncapFailures = _CirbhUmtsErrorsCompEncapFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 8),
    _CirbhUmtsErrorsCompEncapFailures_Type()
)
cirbhUmtsErrorsCompEncapFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompEncapFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompEncapFailures.setUnits("failures")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompEncapFailures.setDescription("The number of times compression failed because of encapsulation errors.")
_CirbhUmtsErrorsCompQosDrops_Type = Counter32
_CirbhUmtsErrorsCompQosDrops_Object = MibTableColumn
cirbhUmtsErrorsCompQosDrops = _CirbhUmtsErrorsCompQosDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 9),
    _CirbhUmtsErrorsCompQosDrops_Type()
)
cirbhUmtsErrorsCompQosDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompQosDrops.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompQosDrops.setUnits("drops")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsCompQosDrops.setDescription("The number of times compression failed because of quality of service errors or traffic load.")
_CirbhUmtsErrorsShorthaulPakFailures_Type = Counter32
_CirbhUmtsErrorsShorthaulPakFailures_Object = MibTableColumn
cirbhUmtsErrorsShorthaulPakFailures = _CirbhUmtsErrorsShorthaulPakFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 10),
    _CirbhUmtsErrorsShorthaulPakFailures_Type()
)
cirbhUmtsErrorsShorthaulPakFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsShorthaulPakFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsShorthaulPakFailures.setUnits("occurrences")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsShorthaulPakFailures.setDescription("Unable to allocate packet used to send data on shorthaul interface.")
_CirbhUmtsErrorsUmtsEncapFailures_Type = Counter32
_CirbhUmtsErrorsUmtsEncapFailures_Object = MibTableColumn
cirbhUmtsErrorsUmtsEncapFailures = _CirbhUmtsErrorsUmtsEncapFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 11),
    _CirbhUmtsErrorsUmtsEncapFailures_Type()
)
cirbhUmtsErrorsUmtsEncapFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsUmtsEncapFailures.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsUmtsEncapFailures.setUnits("occurences")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsUmtsEncapFailures.setDescription("The UMTS encapsulate failures.")
_CirbhUmtsErrorsLocalPvcDrops_Type = Counter32
_CirbhUmtsErrorsLocalPvcDrops_Object = MibTableColumn
cirbhUmtsErrorsLocalPvcDrops = _CirbhUmtsErrorsLocalPvcDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 12),
    _CirbhUmtsErrorsLocalPvcDrops_Type()
)
cirbhUmtsErrorsLocalPvcDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsLocalPvcDrops.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsLocalPvcDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsLocalPvcDrops.setDescription("Packet dropped because local PVC was unavailable.")
_CirbhUmtsErrorsRemotePvcDrops_Type = Counter32
_CirbhUmtsErrorsRemotePvcDrops_Object = MibTableColumn
cirbhUmtsErrorsRemotePvcDrops = _CirbhUmtsErrorsRemotePvcDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 13),
    _CirbhUmtsErrorsRemotePvcDrops_Type()
)
cirbhUmtsErrorsRemotePvcDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsRemotePvcDrops.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsRemotePvcDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsRemotePvcDrops.setDescription("Packet dropped because remote PVC was unavailable.")
_CirbhUmtsErrorsBackhaulDrops_Type = Counter32
_CirbhUmtsErrorsBackhaulDrops_Object = MibTableColumn
cirbhUmtsErrorsBackhaulDrops = _CirbhUmtsErrorsBackhaulDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 6, 1, 14),
    _CirbhUmtsErrorsBackhaulDrops_Type()
)
cirbhUmtsErrorsBackhaulDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsBackhaulDrops.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsBackhaulDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cirbhUmtsErrorsBackhaulDrops.setDescription("Packets dropped on backhaul.")
_CirbhShortHaulBulkTable_Object = MibTable
cirbhShortHaulBulkTable = _CirbhShortHaulBulkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 7)
)
if mibBuilder.loadTexts:
    cirbhShortHaulBulkTable.setStatus("current")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkTable.setDescription("This table provides historical information on the amount of backhaul traffic contributed by each interface.")
_CirbhShortHaulBulkTableEntry_Object = MibTableRow
cirbhShortHaulBulkTableEntry = _CirbhShortHaulBulkTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 7, 1)
)
cirbhShortHaulBulkTableEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulBulkHistory"),
)
if mibBuilder.loadTexts:
    cirbhShortHaulBulkTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkTableEntry.setDescription("Each entry represents the average traffic for last second. Each entry provides information on traffic rates for raw and compressed data.")
_CirbhShortHaulBulkHistory_Type = CirbhHistoryIndex
_CirbhShortHaulBulkHistory_Object = MibTableColumn
cirbhShortHaulBulkHistory = _CirbhShortHaulBulkHistory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 7, 1, 1),
    _CirbhShortHaulBulkHistory_Type()
)
cirbhShortHaulBulkHistory.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkHistory.setStatus("current")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkHistory.setDescription("An index used to access history of cirbhShortHaulBulkDataTable objects.")
_CirbhShortHaulBulkTimeStamp_Type = TimeStamp
_CirbhShortHaulBulkTimeStamp_Object = MibTableColumn
cirbhShortHaulBulkTimeStamp = _CirbhShortHaulBulkTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 7, 1, 2),
    _CirbhShortHaulBulkTimeStamp_Type()
)
cirbhShortHaulBulkTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkTimeStamp.setDescription("Time when sample was collected.")


class _CirbhShortHaulBulkBaseUnit_Type(Unsigned32):
    """Custom type cirbhShortHaulBulkBaseUnit based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(256, 2147483647),
    )


_CirbhShortHaulBulkBaseUnit_Type.__name__ = "Unsigned32"
_CirbhShortHaulBulkBaseUnit_Object = MibTableColumn
cirbhShortHaulBulkBaseUnit = _CirbhShortHaulBulkBaseUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 7, 1, 3),
    _CirbhShortHaulBulkBaseUnit_Type()
)
cirbhShortHaulBulkBaseUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkBaseUnit.setStatus("current")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkBaseUnit.setUnits("Bytes")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkBaseUnit.setDescription("The Base Unit is an integer used to provide a range of bytes rates provided in the cirbhShortHaulBulkUtil object. All values in the cirbhShortHaulBulkUtil object share the same base unit.")


class _CirbhShortHaulBulkUtil_Type(OctetString):
    """Custom type cirbhShortHaulBulkUtil based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_CirbhShortHaulBulkUtil_Type.__name__ = "OctetString"
_CirbhShortHaulBulkUtil_Object = MibTableColumn
cirbhShortHaulBulkUtil = _CirbhShortHaulBulkUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 1, 3, 7, 1, 4),
    _CirbhShortHaulBulkUtil_Type()
)
cirbhShortHaulBulkUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkUtil.setStatus("current")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkUtil.setUnits("Bytes/Second")
if mibBuilder.loadTexts:
    cirbhShortHaulBulkUtil.setDescription("This object provides the amount of traffic transmitted in a particular shorthaul. The object contains 1 to 128 pairs. The length of the octet string can be used to calculate number of pairs. The information is in the following format were each rate is stored as single byte. [rx,tx] * 128 The approximated rate can be calculated by multiplying value from cirbhShortHaulBulkUtil times value in the cirbhShortHaulBulkBaseUnit.")
_CirbhBackHaul_ObjectIdentity = ObjectIdentity
cirbhBackHaul = _CirbhBackHaul_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2)
)
_CirbhBackHaulInfo_ObjectIdentity = ObjectIdentity
cirbhBackHaulInfo = _CirbhBackHaulInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1)
)
_CirbhBackHaulTable_Object = MibTable
cirbhBackHaulTable = _CirbhBackHaulTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cirbhBackHaulTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulTable.setDescription("This table provides information on backHaul links.")
_CirbhBackHaulEntry_Object = MibTableRow
cirbhBackHaulEntry = _CirbhBackHaulEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 1, 1)
)
cirbhBackHaulEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cirbhBackHaulEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulEntry.setDescription("Each entry represents a backhaul link between BSC and a particular BTS site.")
_CirbhBackHaulAdjectSerialNum_Type = SnmpAdminString
_CirbhBackHaulAdjectSerialNum_Object = MibTableColumn
cirbhBackHaulAdjectSerialNum = _CirbhBackHaulAdjectSerialNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 1, 1, 1),
    _CirbhBackHaulAdjectSerialNum_Type()
)
cirbhBackHaulAdjectSerialNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulAdjectSerialNum.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulAdjectSerialNum.setDescription("This object provides the serial number of the adjacent device supporting the backhaul connection. This object contains the same value as the corresponding entPhysicalSerialNum object. The type of object like chassis or module is provided by the cirbhBackHaulAdjectVendorType object.")
_CirbhBackHaulAdjectVendorType_Type = AutonomousType
_CirbhBackHaulAdjectVendorType_Object = MibTableColumn
cirbhBackHaulAdjectVendorType = _CirbhBackHaulAdjectVendorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 1, 1, 2),
    _CirbhBackHaulAdjectVendorType_Type()
)
cirbhBackHaulAdjectVendorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulAdjectVendorType.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulAdjectVendorType.setDescription("This object provides the vendor type of the adjacent device supporting backhaul connection. This object contains the same value as the corresponding entPhysicalVendorType object.")
_CirbhBackHaulRcvdUtilState_Type = CirbhBackHaulUtilizationState
_CirbhBackHaulRcvdUtilState_Object = MibTableColumn
cirbhBackHaulRcvdUtilState = _CirbhBackHaulRcvdUtilState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 1, 1, 3),
    _CirbhBackHaulRcvdUtilState_Type()
)
cirbhBackHaulRcvdUtilState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulRcvdUtilState.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulRcvdUtilState.setDescription("The utilization state for traffic received on backhaul multilink. The following objects will be used to calculate link utilization state: cirbhBackHaulAcceptableThreshold cirbhBackHaulWarningThreshold cirbhBackHaulOverloadedThreshold")
_CirbhBackHaulSentUtilState_Type = CirbhBackHaulUtilizationState
_CirbhBackHaulSentUtilState_Object = MibTableColumn
cirbhBackHaulSentUtilState = _CirbhBackHaulSentUtilState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 1, 1, 4),
    _CirbhBackHaulSentUtilState_Type()
)
cirbhBackHaulSentUtilState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulSentUtilState.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulSentUtilState.setDescription("The utilization state for traffic transmitted on backhaul multilink. The following objects will be used to calculate link utilization state: cirbhBackHaulAcceptableThreshold cirbhBackHaulWarningThreshold cirbhBackHaulOverloadedThreshold")
_CirbhBackHaulRcvdUtil_Type = CirbhBackHaulUtilization
_CirbhBackHaulRcvdUtil_Object = MibTableColumn
cirbhBackHaulRcvdUtil = _CirbhBackHaulRcvdUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 1, 1, 5),
    _CirbhBackHaulRcvdUtil_Type()
)
cirbhBackHaulRcvdUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulRcvdUtil.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulRcvdUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulRcvdUtil.setDescription("The average receive utilization of the link over the last second.")
_CirbhBackHaulSentUtil_Type = CirbhBackHaulUtilization
_CirbhBackHaulSentUtil_Object = MibTableColumn
cirbhBackHaulSentUtil = _CirbhBackHaulSentUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 1, 1, 6),
    _CirbhBackHaulSentUtil_Type()
)
cirbhBackHaulSentUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulSentUtil.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulSentUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulSentUtil.setDescription("The average transmit utilization of the link over the last second.")
_CirbhBackHaulShortHaulTable_Object = MibTable
cirbhBackHaulShortHaulTable = _CirbhBackHaulShortHaulTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 2)
)
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulTable.setDescription("This table lists the associations between shorthaul and backhaul interfaces.")
_CirbhBackHaulShortHaulEntry_Object = MibTableRow
cirbhBackHaulShortHaulEntry = _CirbhBackHaulShortHaulEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 2, 1)
)
cirbhBackHaulShortHaulEntry.setIndexNames(
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulShortHaulBhIndex"),
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulShortHaulShIndex"),
)
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulEntry.setDescription("An entry indicates a single association between a backhaul and shorthaul interface.")
_CirbhBackHaulShortHaulBhIndex_Type = InterfaceIndex
_CirbhBackHaulShortHaulBhIndex_Object = MibTableColumn
cirbhBackHaulShortHaulBhIndex = _CirbhBackHaulShortHaulBhIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 2, 1, 1),
    _CirbhBackHaulShortHaulBhIndex_Type()
)
cirbhBackHaulShortHaulBhIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulBhIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulBhIndex.setDescription("This object indicates the backhaul interface.")
_CirbhBackHaulShortHaulShIndex_Type = InterfaceIndex
_CirbhBackHaulShortHaulShIndex_Object = MibTableColumn
cirbhBackHaulShortHaulShIndex = _CirbhBackHaulShortHaulShIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 2, 1, 2),
    _CirbhBackHaulShortHaulShIndex_Type()
)
cirbhBackHaulShortHaulShIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulShIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulShIndex.setDescription("This object indicates the shorthaul interface.")
_CirbhBackHaulShortHaulTimestamp_Type = TimeStamp
_CirbhBackHaulShortHaulTimestamp_Object = MibTableColumn
cirbhBackHaulShortHaulTimestamp = _CirbhBackHaulShortHaulTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 1, 2, 1, 3),
    _CirbhBackHaulShortHaulTimestamp_Type()
)
cirbhBackHaulShortHaulTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulTimestamp.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulShortHaulTimestamp.setDescription("This object indicates the value of sysUpTime when the entry was created.")
_CirbhBackHaulStats_ObjectIdentity = ObjectIdentity
cirbhBackHaulStats = _CirbhBackHaulStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2)
)
_CirbhBackHaulHistoryTable_Object = MibTable
cirbhBackHaulHistoryTable = _CirbhBackHaulHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryTable.setDescription("This table provides historical information on traffic distribution on backhaul interface.")
_CirbhBackHaulHistoryEntry_Object = MibTableRow
cirbhBackHaulHistoryEntry = _CirbhBackHaulHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1, 1)
)
cirbhBackHaulHistoryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulHistoryIndex"),
)
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryEntry.setDescription("Each entry provides information on the utilization of backhaul interface. The utilization is broken down by protocol and by direction. An entry is updated in this table every second.")
_CirbhBackHaulHistoryIndex_Type = CirbhHistoryIndex
_CirbhBackHaulHistoryIndex_Object = MibTableColumn
cirbhBackHaulHistoryIndex = _CirbhBackHaulHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1, 1, 1),
    _CirbhBackHaulHistoryIndex_Type()
)
cirbhBackHaulHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryIndex.setDescription("An index used to access history of cirbhBackHaulHistoryTable objects.")
_CirbhBackHaulHistoryRcvdUtil_Type = CirbhBackHaulUtilization
_CirbhBackHaulHistoryRcvdUtil_Object = MibTableColumn
cirbhBackHaulHistoryRcvdUtil = _CirbhBackHaulHistoryRcvdUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1, 1, 2),
    _CirbhBackHaulHistoryRcvdUtil_Type()
)
cirbhBackHaulHistoryRcvdUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryRcvdUtil.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryRcvdUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryRcvdUtil.setDescription("The average receive utilization of link over the last second.")
_CirbhBackHaulHistorySentUtil_Type = CirbhBackHaulUtilization
_CirbhBackHaulHistorySentUtil_Object = MibTableColumn
cirbhBackHaulHistorySentUtil = _CirbhBackHaulHistorySentUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1, 1, 3),
    _CirbhBackHaulHistorySentUtil_Type()
)
cirbhBackHaulHistorySentUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulHistorySentUtil.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistorySentUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulHistorySentUtil.setDescription("The average transmit utilization of link over the last second.")
_CirbhBackHaulHistoryRcvdAbisUtil_Type = CirbhBackHaulUtilization
_CirbhBackHaulHistoryRcvdAbisUtil_Object = MibTableColumn
cirbhBackHaulHistoryRcvdAbisUtil = _CirbhBackHaulHistoryRcvdAbisUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1, 1, 4),
    _CirbhBackHaulHistoryRcvdAbisUtil_Type()
)
cirbhBackHaulHistoryRcvdAbisUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryRcvdAbisUtil.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryRcvdAbisUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryRcvdAbisUtil.setDescription("The average receive utilization of link over the last second that consisted of GSM-Abis traffic.")
_CirbhBackHaulHistorySentAbisUtil_Type = CirbhBackHaulUtilization
_CirbhBackHaulHistorySentAbisUtil_Object = MibTableColumn
cirbhBackHaulHistorySentAbisUtil = _CirbhBackHaulHistorySentAbisUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1, 1, 5),
    _CirbhBackHaulHistorySentAbisUtil_Type()
)
cirbhBackHaulHistorySentAbisUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulHistorySentAbisUtil.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistorySentAbisUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulHistorySentAbisUtil.setDescription("The average transmit utilization of link over the last second that consisted of GSM-Abis traffic.")
_CirbhBackHaulHistoryRcvdUmtsUtil_Type = CirbhBackHaulUtilization
_CirbhBackHaulHistoryRcvdUmtsUtil_Object = MibTableColumn
cirbhBackHaulHistoryRcvdUmtsUtil = _CirbhBackHaulHistoryRcvdUmtsUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1, 1, 6),
    _CirbhBackHaulHistoryRcvdUmtsUtil_Type()
)
cirbhBackHaulHistoryRcvdUmtsUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryRcvdUmtsUtil.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryRcvdUmtsUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryRcvdUmtsUtil.setDescription("The average receive utilization of link over the last second that consisted of UMTS traffic.")
_CirbhBackHaulHistorySentUmtsUtil_Type = CirbhBackHaulUtilization
_CirbhBackHaulHistorySentUmtsUtil_Object = MibTableColumn
cirbhBackHaulHistorySentUmtsUtil = _CirbhBackHaulHistorySentUmtsUtil_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1, 1, 7),
    _CirbhBackHaulHistorySentUmtsUtil_Type()
)
cirbhBackHaulHistorySentUmtsUtil.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulHistorySentUmtsUtil.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistorySentUmtsUtil.setUnits("percent")
if mibBuilder.loadTexts:
    cirbhBackHaulHistorySentUmtsUtil.setDescription("The average transmit utilization of link over the last second that consisted of UMTS traffic.")
_CirbhBackHaulHistoryTimeStamp_Type = TimeStamp
_CirbhBackHaulHistoryTimeStamp_Object = MibTableColumn
cirbhBackHaulHistoryTimeStamp = _CirbhBackHaulHistoryTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 1, 1, 8),
    _CirbhBackHaulHistoryTimeStamp_Type()
)
cirbhBackHaulHistoryTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryTimeStamp.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulHistoryTimeStamp.setDescription("Time when sample was collected.")
_CirbhBackHaulStatsTable_Object = MibTable
cirbhBackHaulStatsTable = _CirbhBackHaulStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2)
)
if mibBuilder.loadTexts:
    cirbhBackHaulStatsTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsTable.setDescription("This table provides current information on the utilization of backhaul interface. One second load samples are collected and the corresponding entry is incremented. The provides a distribution of the traffic load. At the end of an interval the information is collected and used to populate entry in the cirbhBackHaulStatsHistoryTable. The interval is specified by the cirbhBackHaulStatsInterval object. The counters in this table increase until the interval ends at which time they are reset.")
_CirbhBackHaulStatsEntry_Object = MibTableRow
cirbhBackHaulStatsEntry = _CirbhBackHaulStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1)
)
cirbhBackHaulStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsDirection"),
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsTrafficType"),
)
if mibBuilder.loadTexts:
    cirbhBackHaulStatsEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsEntry.setDescription("Each entry contains the distribution of traffic in the current window specified by the cirbhBackHaulStatsInterval object.")
_CirbhStatsDirection_Type = CirbhTrafficDirection
_CirbhStatsDirection_Object = MibTableColumn
cirbhStatsDirection = _CirbhStatsDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 1),
    _CirbhStatsDirection_Type()
)
cirbhStatsDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhStatsDirection.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsDirection.setDescription("The direction of traffic on backhaul.")
_CirbhStatsTrafficType_Type = CirbhTrafficType
_CirbhStatsTrafficType_Object = MibTableColumn
cirbhStatsTrafficType = _CirbhStatsTrafficType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 2),
    _CirbhStatsTrafficType_Type()
)
cirbhStatsTrafficType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhStatsTrafficType.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsTrafficType.setDescription("The type of traffic.")
_CirbhStats000to009Seconds_Type = PerfCurrentCount
_CirbhStats000to009Seconds_Object = MibTableColumn
cirbhStats000to009Seconds = _CirbhStats000to009Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 3),
    _CirbhStats000to009Seconds_Type()
)
cirbhStats000to009Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats000to009Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats000to009Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats000to009Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 0 to 9 percent.")
_CirbhStats010to019Seconds_Type = PerfCurrentCount
_CirbhStats010to019Seconds_Object = MibTableColumn
cirbhStats010to019Seconds = _CirbhStats010to019Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 4),
    _CirbhStats010to019Seconds_Type()
)
cirbhStats010to019Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats010to019Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats010to019Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats010to019Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 10 to 19 percent.")
_CirbhStats020to029Seconds_Type = PerfCurrentCount
_CirbhStats020to029Seconds_Object = MibTableColumn
cirbhStats020to029Seconds = _CirbhStats020to029Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 5),
    _CirbhStats020to029Seconds_Type()
)
cirbhStats020to029Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats020to029Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats020to029Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats020to029Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 20 to 29 percent.")
_CirbhStats030to039Seconds_Type = PerfCurrentCount
_CirbhStats030to039Seconds_Object = MibTableColumn
cirbhStats030to039Seconds = _CirbhStats030to039Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 6),
    _CirbhStats030to039Seconds_Type()
)
cirbhStats030to039Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats030to039Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats030to039Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats030to039Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 30 to 39 percent.")
_CirbhStats040to049Seconds_Type = PerfCurrentCount
_CirbhStats040to049Seconds_Object = MibTableColumn
cirbhStats040to049Seconds = _CirbhStats040to049Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 7),
    _CirbhStats040to049Seconds_Type()
)
cirbhStats040to049Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats040to049Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats040to049Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats040to049Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 40 to 49 percent.")
_CirbhStats050to059Seconds_Type = PerfCurrentCount
_CirbhStats050to059Seconds_Object = MibTableColumn
cirbhStats050to059Seconds = _CirbhStats050to059Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 8),
    _CirbhStats050to059Seconds_Type()
)
cirbhStats050to059Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats050to059Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats050to059Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats050to059Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 50 to 59 percent.")
_CirbhStats060to069Seconds_Type = PerfCurrentCount
_CirbhStats060to069Seconds_Object = MibTableColumn
cirbhStats060to069Seconds = _CirbhStats060to069Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 9),
    _CirbhStats060to069Seconds_Type()
)
cirbhStats060to069Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats060to069Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats060to069Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats060to069Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 60 to 69 percent.")
_CirbhStats070to079Seconds_Type = PerfCurrentCount
_CirbhStats070to079Seconds_Object = MibTableColumn
cirbhStats070to079Seconds = _CirbhStats070to079Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 10),
    _CirbhStats070to079Seconds_Type()
)
cirbhStats070to079Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats070to079Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats070to079Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats070to079Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 70 to 79 percent.")
_CirbhStats080to089Seconds_Type = PerfCurrentCount
_CirbhStats080to089Seconds_Object = MibTableColumn
cirbhStats080to089Seconds = _CirbhStats080to089Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 11),
    _CirbhStats080to089Seconds_Type()
)
cirbhStats080to089Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats080to089Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats080to089Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats080to089Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 80 to 89 percent.")
_CirbhStats090to100Seconds_Type = PerfCurrentCount
_CirbhStats090to100Seconds_Object = MibTableColumn
cirbhStats090to100Seconds = _CirbhStats090to100Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 12),
    _CirbhStats090to100Seconds_Type()
)
cirbhStats090to100Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStats090to100Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStats090to100Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStats090to100Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 90 to 100 percent.")
_CirbhStatsTimeStamp_Type = TimeStamp
_CirbhStatsTimeStamp_Object = MibTableColumn
cirbhStatsTimeStamp = _CirbhStatsTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 13),
    _CirbhStatsTimeStamp_Type()
)
cirbhStatsTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsTimeStamp.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsTimeStamp.setDescription("Time when sample was collected.")
_CirbhStatsMaxUtilization_Type = CirbhBackHaulUtilization
_CirbhStatsMaxUtilization_Object = MibTableColumn
cirbhStatsMaxUtilization = _CirbhStatsMaxUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 14),
    _CirbhStatsMaxUtilization_Type()
)
cirbhStatsMaxUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsMaxUtilization.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsMaxUtilization.setDescription("The maximum utilization encountered within interval.")
_CirbhStatsMaxTimeStamp_Type = TimeStamp
_CirbhStatsMaxTimeStamp_Object = MibTableColumn
cirbhStatsMaxTimeStamp = _CirbhStatsMaxTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 2, 2, 2, 1, 15),
    _CirbhStatsMaxTimeStamp_Type()
)
cirbhStatsMaxTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsMaxTimeStamp.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsMaxTimeStamp.setDescription("Time when cirbhStatsMaxUtilization was recorded.")
_CirbhBackHaulStatsHistoryTable_Object = MibTable
cirbhBackHaulStatsHistoryTable = _CirbhBackHaulStatsHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12)
)
if mibBuilder.loadTexts:
    cirbhBackHaulStatsHistoryTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsHistoryTable.setDescription("This table provides historical information of distribution of load on backhaul interfaces.")
_CirbhBackHaulStatsHistoryEntry_Object = MibTableRow
cirbhBackHaulStatsHistoryEntry = _CirbhBackHaulStatsHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1)
)
cirbhBackHaulStatsHistoryEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistoryIndex"),
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistoryDirection"),
    (0, "CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistoryTrafficType"),
)
if mibBuilder.loadTexts:
    cirbhBackHaulStatsHistoryEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhBackHaulStatsHistoryEntry.setDescription("Each entry in this table is the data collected from the cirbhBackHaulStatsTable table.")
_CirbhStatsHistoryIndex_Type = CirbhHistoryIndex
_CirbhStatsHistoryIndex_Object = MibTableColumn
cirbhStatsHistoryIndex = _CirbhStatsHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 1),
    _CirbhStatsHistoryIndex_Type()
)
cirbhStatsHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhStatsHistoryIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistoryIndex.setDescription("An index used to access each 15 minute entry.")
_CirbhStatsHistoryDirection_Type = CirbhTrafficDirection
_CirbhStatsHistoryDirection_Object = MibTableColumn
cirbhStatsHistoryDirection = _CirbhStatsHistoryDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 2),
    _CirbhStatsHistoryDirection_Type()
)
cirbhStatsHistoryDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhStatsHistoryDirection.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistoryDirection.setDescription("The direction of traffic on backhaul.")
_CirbhStatsHistoryTrafficType_Type = CirbhTrafficType
_CirbhStatsHistoryTrafficType_Object = MibTableColumn
cirbhStatsHistoryTrafficType = _CirbhStatsHistoryTrafficType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 3),
    _CirbhStatsHistoryTrafficType_Type()
)
cirbhStatsHistoryTrafficType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cirbhStatsHistoryTrafficType.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistoryTrafficType.setDescription("The type of traffic in backhaul history table.")
_CirbhStatsHistory000to009Seconds_Type = PerfIntervalCount
_CirbhStatsHistory000to009Seconds_Object = MibTableColumn
cirbhStatsHistory000to009Seconds = _CirbhStatsHistory000to009Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 4),
    _CirbhStatsHistory000to009Seconds_Type()
)
cirbhStatsHistory000to009Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory000to009Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory000to009Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory000to009Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 0 to 9 percent.")
_CirbhStatsHistory010to019Seconds_Type = PerfIntervalCount
_CirbhStatsHistory010to019Seconds_Object = MibTableColumn
cirbhStatsHistory010to019Seconds = _CirbhStatsHistory010to019Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 5),
    _CirbhStatsHistory010to019Seconds_Type()
)
cirbhStatsHistory010to019Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory010to019Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory010to019Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory010to019Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 10 to 19 percent.")
_CirbhStatsHistory020to029Seconds_Type = PerfIntervalCount
_CirbhStatsHistory020to029Seconds_Object = MibTableColumn
cirbhStatsHistory020to029Seconds = _CirbhStatsHistory020to029Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 6),
    _CirbhStatsHistory020to029Seconds_Type()
)
cirbhStatsHistory020to029Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory020to029Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory020to029Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory020to029Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 20 to 29 percent.")
_CirbhStatsHistory030to039Seconds_Type = PerfIntervalCount
_CirbhStatsHistory030to039Seconds_Object = MibTableColumn
cirbhStatsHistory030to039Seconds = _CirbhStatsHistory030to039Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 7),
    _CirbhStatsHistory030to039Seconds_Type()
)
cirbhStatsHistory030to039Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory030to039Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory030to039Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory030to039Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 30 to 39 percent.")
_CirbhStatsHistory040to049Seconds_Type = PerfIntervalCount
_CirbhStatsHistory040to049Seconds_Object = MibTableColumn
cirbhStatsHistory040to049Seconds = _CirbhStatsHistory040to049Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 8),
    _CirbhStatsHistory040to049Seconds_Type()
)
cirbhStatsHistory040to049Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory040to049Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory040to049Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory040to049Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 40 to 49 percent.")
_CirbhStatsHistory050to059Seconds_Type = PerfIntervalCount
_CirbhStatsHistory050to059Seconds_Object = MibTableColumn
cirbhStatsHistory050to059Seconds = _CirbhStatsHistory050to059Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 9),
    _CirbhStatsHistory050to059Seconds_Type()
)
cirbhStatsHistory050to059Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory050to059Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory050to059Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory050to059Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 50 to 59 percent.")
_CirbhStatsHistory060to069Seconds_Type = PerfIntervalCount
_CirbhStatsHistory060to069Seconds_Object = MibTableColumn
cirbhStatsHistory060to069Seconds = _CirbhStatsHistory060to069Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 10),
    _CirbhStatsHistory060to069Seconds_Type()
)
cirbhStatsHistory060to069Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory060to069Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory060to069Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory060to069Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 60 to 69 percent.")
_CirbhStatsHistory070to079Seconds_Type = PerfIntervalCount
_CirbhStatsHistory070to079Seconds_Object = MibTableColumn
cirbhStatsHistory070to079Seconds = _CirbhStatsHistory070to079Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 11),
    _CirbhStatsHistory070to079Seconds_Type()
)
cirbhStatsHistory070to079Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory070to079Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory070to079Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory070to079Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 70 to 79 percent.")
_CirbhStatsHistory080to089Seconds_Type = PerfIntervalCount
_CirbhStatsHistory080to089Seconds_Object = MibTableColumn
cirbhStatsHistory080to089Seconds = _CirbhStatsHistory080to089Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 12),
    _CirbhStatsHistory080to089Seconds_Type()
)
cirbhStatsHistory080to089Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory080to089Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory080to089Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory080to089Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 80 to 89 percent.")
_CirbhStatsHistory090to100Seconds_Type = PerfIntervalCount
_CirbhStatsHistory090to100Seconds_Object = MibTableColumn
cirbhStatsHistory090to100Seconds = _CirbhStatsHistory090to100Seconds_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 13),
    _CirbhStatsHistory090to100Seconds_Type()
)
cirbhStatsHistory090to100Seconds.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistory090to100Seconds.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistory090to100Seconds.setUnits("seconds")
if mibBuilder.loadTexts:
    cirbhStatsHistory090to100Seconds.setDescription("The total numbers of seconds during which the backhaul link was utilized from 90 to 100 percent.")
_CirbhStatsHistoryTimeStamp_Type = TimeStamp
_CirbhStatsHistoryTimeStamp_Object = MibTableColumn
cirbhStatsHistoryTimeStamp = _CirbhStatsHistoryTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 14),
    _CirbhStatsHistoryTimeStamp_Type()
)
cirbhStatsHistoryTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistoryTimeStamp.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistoryTimeStamp.setDescription("End time when sample was collected.")
_CirbhStatsHistoryMaxUtilization_Type = CirbhBackHaulUtilization
_CirbhStatsHistoryMaxUtilization_Object = MibTableColumn
cirbhStatsHistoryMaxUtilization = _CirbhStatsHistoryMaxUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 15),
    _CirbhStatsHistoryMaxUtilization_Type()
)
cirbhStatsHistoryMaxUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistoryMaxUtilization.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistoryMaxUtilization.setDescription("The maximum utilization encountered within interval.")
_CirbhStatsHistoryMaxTimeStamp_Type = TimeStamp
_CirbhStatsHistoryMaxTimeStamp_Object = MibTableColumn
cirbhStatsHistoryMaxTimeStamp = _CirbhStatsHistoryMaxTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 16),
    _CirbhStatsHistoryMaxTimeStamp_Type()
)
cirbhStatsHistoryMaxTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistoryMaxTimeStamp.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistoryMaxTimeStamp.setDescription("Time when cirbhStatsHistoryMaxUtilization was recorded.")
_CirbhStatsHistoryAverage_Type = CirbhBackHaulUtilization
_CirbhStatsHistoryAverage_Object = MibTableColumn
cirbhStatsHistoryAverage = _CirbhStatsHistoryAverage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 2, 12, 1, 17),
    _CirbhStatsHistoryAverage_Type()
)
cirbhStatsHistoryAverage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cirbhStatsHistoryAverage.setStatus("obsolete")
if mibBuilder.loadTexts:
    cirbhStatsHistoryAverage.setDescription("The average utilization over the specified time period.")
_CirbhNotifEnables_ObjectIdentity = ObjectIdentity
cirbhNotifEnables = _CirbhNotifEnables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 3)
)


class _CirbhGsmAlarmNotifEnabled_Type(TruthValue):
    """Custom type cirbhGsmAlarmNotifEnabled based on TruthValue"""
    defaultValue = 2


_CirbhGsmAlarmNotifEnabled_Type.__name__ = "TruthValue"
_CirbhGsmAlarmNotifEnabled_Object = MibScalar
cirbhGsmAlarmNotifEnabled = _CirbhGsmAlarmNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 3, 1),
    _CirbhGsmAlarmNotifEnabled_Type()
)
cirbhGsmAlarmNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhGsmAlarmNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cirbhGsmAlarmNotifEnabled.setDescription("This object specifies whether the agent should generate the ciscoIpRanBackHaulGsmAlarm defined in this MIB module. 'true' Indicates that ciscoIpRanBackHaulGsmAlarm notification is to be generated. 'false' Indicates that ciscoIpRanBackHaulGsmAlarm notification generation is disabled.")


class _CirbhUmtsAlarmNotifEnabled_Type(TruthValue):
    """Custom type cirbhUmtsAlarmNotifEnabled based on TruthValue"""
    defaultValue = 2


_CirbhUmtsAlarmNotifEnabled_Type.__name__ = "TruthValue"
_CirbhUmtsAlarmNotifEnabled_Object = MibScalar
cirbhUmtsAlarmNotifEnabled = _CirbhUmtsAlarmNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 3, 2),
    _CirbhUmtsAlarmNotifEnabled_Type()
)
cirbhUmtsAlarmNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cirbhUmtsAlarmNotifEnabled.setDescription("This object specifies whether the agent should generate the ciscoIpRanBackHaulUmtsAlarm defined in this MIB module. 'true' Indicates that ciscoIpRanBackHaulUmtsAlarm notification is to be generated. 'false' Indicates that ciscoIpRanBackHaulUmtsAlarm notification generation is disabled.")


class _CirbhUtilNotifEnabled_Type(TruthValue):
    """Custom type cirbhUtilNotifEnabled based on TruthValue"""
    defaultValue = 2


_CirbhUtilNotifEnabled_Type.__name__ = "TruthValue"
_CirbhUtilNotifEnabled_Object = MibScalar
cirbhUtilNotifEnabled = _CirbhUtilNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 1, 3, 3),
    _CirbhUtilNotifEnabled_Type()
)
cirbhUtilNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cirbhUtilNotifEnabled.setStatus("deprecated")
if mibBuilder.loadTexts:
    cirbhUtilNotifEnabled.setDescription("This object specifies whether the agent should generate the ciscoIpRanBackHaulRcvdUtil or ciscoIpRanBackHaulSentUtil defined in this MIB module. 'true' Indicates that ciscoIpRanBackHaulRcvdUtil and ciscoIpRanBackHaulSentUtil notifications are to be generated. 'false' Indicates that ciscoIpRanBackHaulRcvdUtil and ciscoIpRanBackHaulSentUtil notifications generation is disabled.")
_CiscoIpRanBackHaulMIBConform_ObjectIdentity = ObjectIdentity
ciscoIpRanBackHaulMIBConform = _CiscoIpRanBackHaulMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2)
)
_CiscoIpRanBackHaulMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpRanBackHaulMIBCompliances = _CiscoIpRanBackHaulMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 1)
)
_CiscoIpRanBackHaulMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpRanBackHaulMIBGroups = _CiscoIpRanBackHaulMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2)
)

# Managed Objects groups

ciscoIpRanBackHaulScalarsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 1)
)
ciscoIpRanBackHaulScalarsGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhSnmpTrafficMode"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhLocation"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulStatsInterval"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulStatsEntries"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulAcceptableThreshold"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulWarningThreshold"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulOverloadedThreshold"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulUtilInterval"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmNotifEnabled"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmNotifEnabled"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUtilNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulScalarsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulScalarsGroup.setDescription("Cisco IP RAN Input Scalars Group.")

ciscoIpRanBackHaulConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 2)
)
ciscoIpRanBackHaulConfigGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoProtocol"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoLocalAddrType"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoLocalAddr"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoLocalPortNumber"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoRemoteAddrType"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoRemoteAddr"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoRemotePortNumber"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulConfigGroup.setDescription("Cisco IP RAN Configuration Group.")

ciscoIpRanBackHaulStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 3)
)
ciscoIpRanBackHaulStatsGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsRcvdSamples"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsSentSamples"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsRcvdBackHaulPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsSentBackHaulPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsRcvdBackHaulBytes"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsSentBackHaulBytes"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulStatsGroup.setDescription("Cisco IP RAN Backhaul Statistics Group.")

ciscoIpRanBackHaulAlarmGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 4)
)
ciscoIpRanBackHaulAlarmGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmConnectState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmLocalState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmRemoteState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmRedundancyState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsConnectionState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsConnectionRedundState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmRxLocalState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmRxRemoteState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmTxLocalState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmTxRemoteState"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulAlarmGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulAlarmGroup.setDescription("Cisco IP RAN Alarm Group.")

ciscoIpRanBackHaulErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 5)
)
ciscoIpRanBackHaulErrorsGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhPeerNotReadyDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhPeerNotActiveDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhInvalidPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhLostRcvdPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhLostSentPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhMissedPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhMissedLatePackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhMissedLostPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhMissedNoMemPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsBhMissedResetPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsDecompFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsCompFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsCompNoPacketFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsCompNoIntFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsCompIntDownFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsCompEncapFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhErrorsCompQosDrops"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulErrorsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulErrorsGroup.setDescription("Cisco protocol errors Group.")

ciscoIpRanBackHaulHistoryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 6)
)
ciscoIpRanBackHaulHistoryGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulRcvdRate"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulSentRate"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulRcvdCompressRate"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulSentCompressRate"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulTimeStamp"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulRcvdUtilization"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulSentUtilization"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulRcvdUtilState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulSentUtilState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulRcvdUtil"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulSentUtil"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulAdjectSerialNum"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulAdjectVendorType"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulHistoryRcvdUtil"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulHistorySentUtil"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulHistoryRcvdAbisUtil"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulHistorySentAbisUtil"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulHistoryRcvdUmtsUtil"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulHistorySentUmtsUtil"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulHistoryTimeStamp"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats000to009Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats010to019Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats020to029Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats030to039Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats040to049Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats050to059Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats060to069Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats070to079Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats080to089Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStats090to100Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsTimeStamp"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsMaxUtilization"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsMaxTimeStamp"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory000to009Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory010to019Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory020to029Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory030to039Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory040to049Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory050to059Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory060to069Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory070to079Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory080to089Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistory090to100Seconds"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistoryTimeStamp"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistoryMaxUtilization"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistoryMaxTimeStamp"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhStatsHistoryAverage"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulHistoryGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulHistoryGroup.setDescription("Cisco IP RAN Utilization History Group.")

ciscoIpRanBackHaulShortHaulGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 8)
)
ciscoIpRanBackHaulShortHaulGroup.setObjects(
    ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulShortHaulTimestamp")
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulShortHaulGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulShortHaulGroup.setDescription("Cisco IP RAN Backhaul to Shorthaul Group.")

ciscoIpRanBackHaulAlarmGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 9)
)
ciscoIpRanBackHaulAlarmGroupSup1.setObjects(
    ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsConnectionRootIfIndex")
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulAlarmGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulAlarmGroupSup1.setDescription("Additional objects for Cisco IP RAN Alarm Group.")

ciscoIpRanBackHaulScalarsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 10)
)
ciscoIpRanBackHaulScalarsGroupRev2.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhSnmpTrafficMode"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhLocation"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmNotifEnabled"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmNotifEnabled"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulScalarsGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulScalarsGroupRev2.setDescription("Cisco IP RAN Input Scalars Group.")

ciscoIpRanBackHaulConfigGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 11)
)
ciscoIpRanBackHaulConfigGroupSup2.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoAdjectSerialNum"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoAdjectVendorType"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoBackhaulRxIfIndex"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoBackhaulTxIfIndex"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoShBulkLastIndex"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulConfigGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulConfigGroupSup2.setDescription("Cisco IP RAN Configuration Group Sup2.")

ciscoIpRanBackHaulHistoryGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 12)
)
ciscoIpRanBackHaulHistoryGroupRev2.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulRcvdRate"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulSentRate"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulRcvdCompressRate"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulSentCompressRate"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulTimeStamp"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulRcvdUtilization"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulSentUtilization"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulBulkTimeStamp"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulBulkBaseUnit"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulBulkUtil"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulHistoryGroupRev2.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulHistoryGroupRev2.setDescription("Cisco IP RAN Utilization History Group.")

ciscoIpRanBackHaulCongestionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 14)
)
ciscoIpRanBackHaulCongestionGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhCongestionEnabled"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhCongestionDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhCongestionDroppedBytes"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhCongestionEvents"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhCongestionActive"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhCongestionDuration"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulCongestionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulCongestionGroup.setDescription("Cisco IP RAN congestion object group.")

ciscoIpRanBackHaulGsmErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 15)
)
ciscoIpRanBackHaulGsmErrorsGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsPeerNotReadyDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsPeerNotActiveDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsInvalidPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsLostRcvdPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsLostSentPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsMissedPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsMissedLatePackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsMissedLostPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsMissedNoMemPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsMissedResetPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsDecompFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsCompFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsCompNoPacketFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsCompNoIntFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsCompIntDownFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsCompEncapFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsCompQosDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsFastSendFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsTxPacketFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsTxNoBuffers"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsTxResets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsOverruns"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsInterruptFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsLateArrivals"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmErrorsEarlyArrivals"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulGsmErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulGsmErrorsGroup.setDescription("Cisco GSM-Abis protocol errors Group.")

ciscoIpRanBackHaulUmtsErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 16)
)
ciscoIpRanBackHaulUmtsErrorsGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsPeerNotReadyDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsInvalidPackets"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsDecompFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsCompFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsCompNoPacketFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsCompNoIntFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsCompIntDownFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsCompEncapFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsCompQosDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsShorthaulPakFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsUmtsEncapFailures"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsLocalPvcDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsRemotePvcDrops"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsErrorsBackhaulDrops"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulUmtsErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulUmtsErrorsGroup.setDescription("Cisco UMTS-Iub protocol errors Group.")

ciscoIpRanBackHaulConfigGroupSup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 17)
)
ciscoIpRanBackHaulConfigGroupSup3.setObjects(
    ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhInfoOptimizeTraffic")
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulConfigGroupSup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulConfigGroupSup3.setDescription("Cisco IP RAN Configuration Group for Optimization.")

ciscoIpRanBackHaulHistoryGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 18)
)
ciscoIpRanBackHaulHistoryGroupRev3.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulBulkTimeStamp"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulBulkBaseUnit"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhShortHaulBulkUtil"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulHistoryGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulHistoryGroupRev3.setDescription("Cisco IP RAN Utilization History Group.")


# Notification objects

ciscoIpRanBackHaulGsmAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 0, 1)
)
ciscoIpRanBackHaulGsmAlarm.setObjects(
      *(("IF-MIB", "ifDescr"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmConnectState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmLocalState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmRemoteState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhGsmAlarmRedundancyState"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulGsmAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulGsmAlarm.setDescription("This notification is generated whenever the values of the specified objects change.")

ciscoIpRanBackHaulUmtsAlarm = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 0, 2)
)
ciscoIpRanBackHaulUmtsAlarm.setObjects(
      *(("IF-MIB", "ifDescr"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsConnectionState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmRxLocalState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmRxRemoteState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmTxLocalState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsAlarmTxRemoteState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhUmtsConnectionRedundState"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulUmtsAlarm.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulUmtsAlarm.setDescription("This notification is generated whenever the values of the specified objects change.")

ciscoIpRanBackHaulRcvdUtil = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 0, 3)
)
ciscoIpRanBackHaulRcvdUtil.setObjects(
      *(("IF-MIB", "ifDescr"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulRcvdUtilState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulRcvdUtil"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulRcvdUtil.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulRcvdUtil.setDescription("This notification is generated once for the interval specified by the cirbhBackHaulStatsInterval object for the following state transitions. 'acceptable' -> 'warning' 'acceptable' -> 'overloaded' 'warning' -> 'overloaded' At the end of the interval specified by the cirbhBackHaulUtilInterval object another notification will be generated if the current state is different from state sent in last notification.")

ciscoIpRanBackHaulSentUtil = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 0, 4)
)
ciscoIpRanBackHaulSentUtil.setObjects(
      *(("IF-MIB", "ifDescr"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulSentUtilState"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "cirbhBackHaulSentUtil"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulSentUtil.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulSentUtil.setDescription("This notification is generated once for the interval specified by the cirbhBackHaulStatsInterval object for the following state transitions. 'acceptable' -> 'warning' 'acceptable' -> 'overloaded' 'warning' -> 'overloaded' At the end of the interval specified by the cirbhBackHaulUtilInterval object another notification will be generated if the current state is different from state sent in last notification.")


# Notifications groups

ciscoIpRanBackHaulNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 7)
)
ciscoIpRanBackHaulNotifGroup.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulGsmAlarm"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulUmtsAlarm"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulRcvdUtil"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulSentUtil"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulNotifGroup.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulNotifGroup.setDescription("Cisco IP RAN Notifications.")

ciscoIpRanBackHaulNotifGroupRev2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 2, 13)
)
ciscoIpRanBackHaulNotifGroupRev2.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulGsmAlarm"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulUmtsAlarm"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulNotifGroupRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulNotifGroupRev2.setDescription("Cisco IP RAN Notifications.")


# Agent capabilities


# Module compliance

ciscoIpRanBackHaulMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 1, 1)
)
ciscoIpRanBackHaulMIBCompliance.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulScalarsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulConfigGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulStatsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulAlarmGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulErrorsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulHistoryGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-IP-RAN-BACKHAUL-MIB.my managment information base.")

ciscoIpRanBackHaulMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 1, 2)
)
ciscoIpRanBackHaulMIBComplianceRev1.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulScalarsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulConfigGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulStatsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulAlarmGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulErrorsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulHistoryGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulNotifGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulShortHaulGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulAlarmGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIBComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-IP-RAN-BACKHAUL-MIB.my managment information base.")

ciscoIpRanBackHaulMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 1, 3)
)
ciscoIpRanBackHaulMIBComplianceRev2.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulScalarsGroupRev2"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulConfigGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulConfigGroupSup2"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulConfigGroupSup3"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulStatsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulAlarmGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulHistoryGroupRev2"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulNotifGroupRev2"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulAlarmGroupSup1"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulCongestionGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulGsmErrorsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulUmtsErrorsGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIBComplianceRev2.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIBComplianceRev2.setDescription("The compliance statement for entities which implement the CISCO-IP-RAN-BACKHAUL-MIB.my managment information base.")

ciscoIpRanBackHaulMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 483, 2, 1, 4)
)
ciscoIpRanBackHaulMIBComplianceRev3.setObjects(
      *(("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulScalarsGroupRev2"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulConfigGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulConfigGroupSup2"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulConfigGroupSup3"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulStatsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulAlarmGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulHistoryGroupRev3"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulNotifGroupRev2"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulAlarmGroupSup1"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulCongestionGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulGsmErrorsGroup"),
        ("CISCO-IP-RAN-BACKHAUL-MIB", "ciscoIpRanBackHaulUmtsErrorsGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpRanBackHaulMIBComplianceRev3.setDescription("The compliance statement for entities which implement the CISCO-IP-RAN-BACKHAUL-MIB.my managment information base.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-RAN-BACKHAUL-MIB",
    **{"CirbhAlarmState": CirbhAlarmState,
       "CirbhBackHaulUtilization": CirbhBackHaulUtilization,
       "CirbhBackHaulUtilizationState": CirbhBackHaulUtilizationState,
       "CirbhCommpressInterfaceRate": CirbhCommpressInterfaceRate,
       "CirbhConnectGsmState": CirbhConnectGsmState,
       "CirbhConnectUmtsState": CirbhConnectUmtsState,
       "CirbhHistoryIndex": CirbhHistoryIndex,
       "CirbhProtocol": CirbhProtocol,
       "CirbhRawInterfaceRate": CirbhRawInterfaceRate,
       "CirbhRedundancyState": CirbhRedundancyState,
       "CirbhShortHaulUtilization": CirbhShortHaulUtilization,
       "CirbhTrafficDirection": CirbhTrafficDirection,
       "CirbhTrafficType": CirbhTrafficType,
       "ciscoIpRanBackHaulMIB": ciscoIpRanBackHaulMIB,
       "ciscoIpRanBackHaulMIBNotifs": ciscoIpRanBackHaulMIBNotifs,
       "ciscoIpRanBackHaulGsmAlarm": ciscoIpRanBackHaulGsmAlarm,
       "ciscoIpRanBackHaulUmtsAlarm": ciscoIpRanBackHaulUmtsAlarm,
       "ciscoIpRanBackHaulRcvdUtil": ciscoIpRanBackHaulRcvdUtil,
       "ciscoIpRanBackHaulSentUtil": ciscoIpRanBackHaulSentUtil,
       "ciscoIpRanBackHaulMIBObjects": ciscoIpRanBackHaulMIBObjects,
       "cirbhScalars": cirbhScalars,
       "cirbhSnmpTrafficMode": cirbhSnmpTrafficMode,
       "cirbhLocation": cirbhLocation,
       "cirbhBackHaulStatsInterval": cirbhBackHaulStatsInterval,
       "cirbhBackHaulStatsEntries": cirbhBackHaulStatsEntries,
       "cirbhBackHaulAcceptableThreshold": cirbhBackHaulAcceptableThreshold,
       "cirbhBackHaulWarningThreshold": cirbhBackHaulWarningThreshold,
       "cirbhBackHaulOverloadedThreshold": cirbhBackHaulOverloadedThreshold,
       "cirbhBackHaulUtilInterval": cirbhBackHaulUtilInterval,
       "cirbhObjects": cirbhObjects,
       "cirbhShortHaul": cirbhShortHaul,
       "cirbhShortHaulInfo": cirbhShortHaulInfo,
       "cirbhInfoTable": cirbhInfoTable,
       "cirbhInfoTableEntry": cirbhInfoTableEntry,
       "cirbhInfoProtocol": cirbhInfoProtocol,
       "cirbhInfoLocalAddrType": cirbhInfoLocalAddrType,
       "cirbhInfoLocalAddr": cirbhInfoLocalAddr,
       "cirbhInfoLocalPortNumber": cirbhInfoLocalPortNumber,
       "cirbhInfoRemoteAddrType": cirbhInfoRemoteAddrType,
       "cirbhInfoRemoteAddr": cirbhInfoRemoteAddr,
       "cirbhInfoRemotePortNumber": cirbhInfoRemotePortNumber,
       "cirbhInfoAdjectSerialNum": cirbhInfoAdjectSerialNum,
       "cirbhInfoAdjectVendorType": cirbhInfoAdjectVendorType,
       "cirbhInfoBackhaulRxIfIndex": cirbhInfoBackhaulRxIfIndex,
       "cirbhInfoBackhaulTxIfIndex": cirbhInfoBackhaulTxIfIndex,
       "cirbhInfoShBulkLastIndex": cirbhInfoShBulkLastIndex,
       "cirbhInfoOptimizeTraffic": cirbhInfoOptimizeTraffic,
       "cirbhShortHaulAlarmInfo": cirbhShortHaulAlarmInfo,
       "cirbhGsmAlarmTable": cirbhGsmAlarmTable,
       "cirbhGsmAlarmTableEntry": cirbhGsmAlarmTableEntry,
       "cirbhGsmAlarmConnectState": cirbhGsmAlarmConnectState,
       "cirbhGsmAlarmLocalState": cirbhGsmAlarmLocalState,
       "cirbhGsmAlarmRemoteState": cirbhGsmAlarmRemoteState,
       "cirbhGsmAlarmRedundancyState": cirbhGsmAlarmRedundancyState,
       "cirbhUmtsConnectionTable": cirbhUmtsConnectionTable,
       "cirbhUmtsConnectionTableEntry": cirbhUmtsConnectionTableEntry,
       "cirbhUmtsConnectionState": cirbhUmtsConnectionState,
       "cirbhUmtsConnectionRedundState": cirbhUmtsConnectionRedundState,
       "cirbhUmtsConnectionRootIfIndex": cirbhUmtsConnectionRootIfIndex,
       "cirbhUmtsAlarmTable": cirbhUmtsAlarmTable,
       "cirbhUmtsAlarmTableEntry": cirbhUmtsAlarmTableEntry,
       "cirbhUmtsAlarmRxLocalState": cirbhUmtsAlarmRxLocalState,
       "cirbhUmtsAlarmRxRemoteState": cirbhUmtsAlarmRxRemoteState,
       "cirbhUmtsAlarmTxLocalState": cirbhUmtsAlarmTxLocalState,
       "cirbhUmtsAlarmTxRemoteState": cirbhUmtsAlarmTxRemoteState,
       "cirbhShortHaulStats": cirbhShortHaulStats,
       "cirbhStatsTable": cirbhStatsTable,
       "cirbhStatsTableEntry": cirbhStatsTableEntry,
       "cirbhStatsRcvdSamples": cirbhStatsRcvdSamples,
       "cirbhStatsSentSamples": cirbhStatsSentSamples,
       "cirbhStatsRcvdBackHaulPackets": cirbhStatsRcvdBackHaulPackets,
       "cirbhStatsSentBackHaulPackets": cirbhStatsSentBackHaulPackets,
       "cirbhStatsRcvdBackHaulBytes": cirbhStatsRcvdBackHaulBytes,
       "cirbhStatsSentBackHaulBytes": cirbhStatsSentBackHaulBytes,
       "cirbhErrorsTable": cirbhErrorsTable,
       "cirbhErrorsTableEntry": cirbhErrorsTableEntry,
       "cirbhErrorsBhPeerNotReadyDrops": cirbhErrorsBhPeerNotReadyDrops,
       "cirbhErrorsBhPeerNotActiveDrops": cirbhErrorsBhPeerNotActiveDrops,
       "cirbhErrorsBhInvalidPackets": cirbhErrorsBhInvalidPackets,
       "cirbhErrorsBhLostRcvdPackets": cirbhErrorsBhLostRcvdPackets,
       "cirbhErrorsBhLostSentPackets": cirbhErrorsBhLostSentPackets,
       "cirbhErrorsBhMissedPackets": cirbhErrorsBhMissedPackets,
       "cirbhErrorsBhMissedLatePackets": cirbhErrorsBhMissedLatePackets,
       "cirbhErrorsBhMissedLostPackets": cirbhErrorsBhMissedLostPackets,
       "cirbhErrorsBhMissedNoMemPackets": cirbhErrorsBhMissedNoMemPackets,
       "cirbhErrorsBhMissedResetPackets": cirbhErrorsBhMissedResetPackets,
       "cirbhErrorsDecompFailures": cirbhErrorsDecompFailures,
       "cirbhErrorsCompFailures": cirbhErrorsCompFailures,
       "cirbhErrorsCompNoPacketFailures": cirbhErrorsCompNoPacketFailures,
       "cirbhErrorsCompNoIntFailures": cirbhErrorsCompNoIntFailures,
       "cirbhErrorsCompIntDownFailures": cirbhErrorsCompIntDownFailures,
       "cirbhErrorsCompEncapFailures": cirbhErrorsCompEncapFailures,
       "cirbhErrorsCompQosDrops": cirbhErrorsCompQosDrops,
       "cirbhShortHaulHistoryTable": cirbhShortHaulHistoryTable,
       "cirbhShortHaulHistoryTableEntry": cirbhShortHaulHistoryTableEntry,
       "cirbhShortHaulHistory": cirbhShortHaulHistory,
       "cirbhShortHaulRcvdRate": cirbhShortHaulRcvdRate,
       "cirbhShortHaulSentRate": cirbhShortHaulSentRate,
       "cirbhShortHaulRcvdCompressRate": cirbhShortHaulRcvdCompressRate,
       "cirbhShortHaulSentCompressRate": cirbhShortHaulSentCompressRate,
       "cirbhShortHaulTimeStamp": cirbhShortHaulTimeStamp,
       "cirbhShortHaulRcvdUtilization": cirbhShortHaulRcvdUtilization,
       "cirbhShortHaulSentUtilization": cirbhShortHaulSentUtilization,
       "cirbhCongestionTable": cirbhCongestionTable,
       "cirbhCongestionTableEntry": cirbhCongestionTableEntry,
       "cirbhCongestionEnabled": cirbhCongestionEnabled,
       "cirbhCongestionDrops": cirbhCongestionDrops,
       "cirbhCongestionDroppedBytes": cirbhCongestionDroppedBytes,
       "cirbhCongestionEvents": cirbhCongestionEvents,
       "cirbhCongestionActive": cirbhCongestionActive,
       "cirbhCongestionDuration": cirbhCongestionDuration,
       "cirbhGsmErrorsTable": cirbhGsmErrorsTable,
       "cirbhGsmErrorsTableEntry": cirbhGsmErrorsTableEntry,
       "cirbhGsmErrorsPeerNotReadyDrops": cirbhGsmErrorsPeerNotReadyDrops,
       "cirbhGsmErrorsPeerNotActiveDrops": cirbhGsmErrorsPeerNotActiveDrops,
       "cirbhGsmErrorsInvalidPackets": cirbhGsmErrorsInvalidPackets,
       "cirbhGsmErrorsLostRcvdPackets": cirbhGsmErrorsLostRcvdPackets,
       "cirbhGsmErrorsLostSentPackets": cirbhGsmErrorsLostSentPackets,
       "cirbhGsmErrorsMissedPackets": cirbhGsmErrorsMissedPackets,
       "cirbhGsmErrorsMissedLatePackets": cirbhGsmErrorsMissedLatePackets,
       "cirbhGsmErrorsMissedLostPackets": cirbhGsmErrorsMissedLostPackets,
       "cirbhGsmErrorsMissedNoMemPackets": cirbhGsmErrorsMissedNoMemPackets,
       "cirbhGsmErrorsMissedResetPackets": cirbhGsmErrorsMissedResetPackets,
       "cirbhGsmErrorsDecompFailures": cirbhGsmErrorsDecompFailures,
       "cirbhGsmErrorsCompFailures": cirbhGsmErrorsCompFailures,
       "cirbhGsmErrorsCompNoPacketFailures": cirbhGsmErrorsCompNoPacketFailures,
       "cirbhGsmErrorsCompNoIntFailures": cirbhGsmErrorsCompNoIntFailures,
       "cirbhGsmErrorsCompIntDownFailures": cirbhGsmErrorsCompIntDownFailures,
       "cirbhGsmErrorsCompEncapFailures": cirbhGsmErrorsCompEncapFailures,
       "cirbhGsmErrorsCompQosDrops": cirbhGsmErrorsCompQosDrops,
       "cirbhGsmErrorsFastSendFailures": cirbhGsmErrorsFastSendFailures,
       "cirbhGsmErrorsTxPacketFailures": cirbhGsmErrorsTxPacketFailures,
       "cirbhGsmErrorsTxNoBuffers": cirbhGsmErrorsTxNoBuffers,
       "cirbhGsmErrorsTxResets": cirbhGsmErrorsTxResets,
       "cirbhGsmErrorsOverruns": cirbhGsmErrorsOverruns,
       "cirbhGsmErrorsInterruptFailures": cirbhGsmErrorsInterruptFailures,
       "cirbhGsmErrorsLateArrivals": cirbhGsmErrorsLateArrivals,
       "cirbhGsmErrorsEarlyArrivals": cirbhGsmErrorsEarlyArrivals,
       "cirbhUmtsErrorsTable": cirbhUmtsErrorsTable,
       "cirbhUmtsErrorsTableEntry": cirbhUmtsErrorsTableEntry,
       "cirbhUmtsErrorsPeerNotReadyDrops": cirbhUmtsErrorsPeerNotReadyDrops,
       "cirbhUmtsErrorsInvalidPackets": cirbhUmtsErrorsInvalidPackets,
       "cirbhUmtsErrorsDecompFailures": cirbhUmtsErrorsDecompFailures,
       "cirbhUmtsErrorsCompFailures": cirbhUmtsErrorsCompFailures,
       "cirbhUmtsErrorsCompNoPacketFailures": cirbhUmtsErrorsCompNoPacketFailures,
       "cirbhUmtsErrorsCompNoIntFailures": cirbhUmtsErrorsCompNoIntFailures,
       "cirbhUmtsErrorsCompIntDownFailures": cirbhUmtsErrorsCompIntDownFailures,
       "cirbhUmtsErrorsCompEncapFailures": cirbhUmtsErrorsCompEncapFailures,
       "cirbhUmtsErrorsCompQosDrops": cirbhUmtsErrorsCompQosDrops,
       "cirbhUmtsErrorsShorthaulPakFailures": cirbhUmtsErrorsShorthaulPakFailures,
       "cirbhUmtsErrorsUmtsEncapFailures": cirbhUmtsErrorsUmtsEncapFailures,
       "cirbhUmtsErrorsLocalPvcDrops": cirbhUmtsErrorsLocalPvcDrops,
       "cirbhUmtsErrorsRemotePvcDrops": cirbhUmtsErrorsRemotePvcDrops,
       "cirbhUmtsErrorsBackhaulDrops": cirbhUmtsErrorsBackhaulDrops,
       "cirbhShortHaulBulkTable": cirbhShortHaulBulkTable,
       "cirbhShortHaulBulkTableEntry": cirbhShortHaulBulkTableEntry,
       "cirbhShortHaulBulkHistory": cirbhShortHaulBulkHistory,
       "cirbhShortHaulBulkTimeStamp": cirbhShortHaulBulkTimeStamp,
       "cirbhShortHaulBulkBaseUnit": cirbhShortHaulBulkBaseUnit,
       "cirbhShortHaulBulkUtil": cirbhShortHaulBulkUtil,
       "cirbhBackHaul": cirbhBackHaul,
       "cirbhBackHaulInfo": cirbhBackHaulInfo,
       "cirbhBackHaulTable": cirbhBackHaulTable,
       "cirbhBackHaulEntry": cirbhBackHaulEntry,
       "cirbhBackHaulAdjectSerialNum": cirbhBackHaulAdjectSerialNum,
       "cirbhBackHaulAdjectVendorType": cirbhBackHaulAdjectVendorType,
       "cirbhBackHaulRcvdUtilState": cirbhBackHaulRcvdUtilState,
       "cirbhBackHaulSentUtilState": cirbhBackHaulSentUtilState,
       "cirbhBackHaulRcvdUtil": cirbhBackHaulRcvdUtil,
       "cirbhBackHaulSentUtil": cirbhBackHaulSentUtil,
       "cirbhBackHaulShortHaulTable": cirbhBackHaulShortHaulTable,
       "cirbhBackHaulShortHaulEntry": cirbhBackHaulShortHaulEntry,
       "cirbhBackHaulShortHaulBhIndex": cirbhBackHaulShortHaulBhIndex,
       "cirbhBackHaulShortHaulShIndex": cirbhBackHaulShortHaulShIndex,
       "cirbhBackHaulShortHaulTimestamp": cirbhBackHaulShortHaulTimestamp,
       "cirbhBackHaulStats": cirbhBackHaulStats,
       "cirbhBackHaulHistoryTable": cirbhBackHaulHistoryTable,
       "cirbhBackHaulHistoryEntry": cirbhBackHaulHistoryEntry,
       "cirbhBackHaulHistoryIndex": cirbhBackHaulHistoryIndex,
       "cirbhBackHaulHistoryRcvdUtil": cirbhBackHaulHistoryRcvdUtil,
       "cirbhBackHaulHistorySentUtil": cirbhBackHaulHistorySentUtil,
       "cirbhBackHaulHistoryRcvdAbisUtil": cirbhBackHaulHistoryRcvdAbisUtil,
       "cirbhBackHaulHistorySentAbisUtil": cirbhBackHaulHistorySentAbisUtil,
       "cirbhBackHaulHistoryRcvdUmtsUtil": cirbhBackHaulHistoryRcvdUmtsUtil,
       "cirbhBackHaulHistorySentUmtsUtil": cirbhBackHaulHistorySentUmtsUtil,
       "cirbhBackHaulHistoryTimeStamp": cirbhBackHaulHistoryTimeStamp,
       "cirbhBackHaulStatsTable": cirbhBackHaulStatsTable,
       "cirbhBackHaulStatsEntry": cirbhBackHaulStatsEntry,
       "cirbhStatsDirection": cirbhStatsDirection,
       "cirbhStatsTrafficType": cirbhStatsTrafficType,
       "cirbhStats000to009Seconds": cirbhStats000to009Seconds,
       "cirbhStats010to019Seconds": cirbhStats010to019Seconds,
       "cirbhStats020to029Seconds": cirbhStats020to029Seconds,
       "cirbhStats030to039Seconds": cirbhStats030to039Seconds,
       "cirbhStats040to049Seconds": cirbhStats040to049Seconds,
       "cirbhStats050to059Seconds": cirbhStats050to059Seconds,
       "cirbhStats060to069Seconds": cirbhStats060to069Seconds,
       "cirbhStats070to079Seconds": cirbhStats070to079Seconds,
       "cirbhStats080to089Seconds": cirbhStats080to089Seconds,
       "cirbhStats090to100Seconds": cirbhStats090to100Seconds,
       "cirbhStatsTimeStamp": cirbhStatsTimeStamp,
       "cirbhStatsMaxUtilization": cirbhStatsMaxUtilization,
       "cirbhStatsMaxTimeStamp": cirbhStatsMaxTimeStamp,
       "cirbhBackHaulStatsHistoryTable": cirbhBackHaulStatsHistoryTable,
       "cirbhBackHaulStatsHistoryEntry": cirbhBackHaulStatsHistoryEntry,
       "cirbhStatsHistoryIndex": cirbhStatsHistoryIndex,
       "cirbhStatsHistoryDirection": cirbhStatsHistoryDirection,
       "cirbhStatsHistoryTrafficType": cirbhStatsHistoryTrafficType,
       "cirbhStatsHistory000to009Seconds": cirbhStatsHistory000to009Seconds,
       "cirbhStatsHistory010to019Seconds": cirbhStatsHistory010to019Seconds,
       "cirbhStatsHistory020to029Seconds": cirbhStatsHistory020to029Seconds,
       "cirbhStatsHistory030to039Seconds": cirbhStatsHistory030to039Seconds,
       "cirbhStatsHistory040to049Seconds": cirbhStatsHistory040to049Seconds,
       "cirbhStatsHistory050to059Seconds": cirbhStatsHistory050to059Seconds,
       "cirbhStatsHistory060to069Seconds": cirbhStatsHistory060to069Seconds,
       "cirbhStatsHistory070to079Seconds": cirbhStatsHistory070to079Seconds,
       "cirbhStatsHistory080to089Seconds": cirbhStatsHistory080to089Seconds,
       "cirbhStatsHistory090to100Seconds": cirbhStatsHistory090to100Seconds,
       "cirbhStatsHistoryTimeStamp": cirbhStatsHistoryTimeStamp,
       "cirbhStatsHistoryMaxUtilization": cirbhStatsHistoryMaxUtilization,
       "cirbhStatsHistoryMaxTimeStamp": cirbhStatsHistoryMaxTimeStamp,
       "cirbhStatsHistoryAverage": cirbhStatsHistoryAverage,
       "cirbhNotifEnables": cirbhNotifEnables,
       "cirbhGsmAlarmNotifEnabled": cirbhGsmAlarmNotifEnabled,
       "cirbhUmtsAlarmNotifEnabled": cirbhUmtsAlarmNotifEnabled,
       "cirbhUtilNotifEnabled": cirbhUtilNotifEnabled,
       "ciscoIpRanBackHaulMIBConform": ciscoIpRanBackHaulMIBConform,
       "ciscoIpRanBackHaulMIBCompliances": ciscoIpRanBackHaulMIBCompliances,
       "ciscoIpRanBackHaulMIBCompliance": ciscoIpRanBackHaulMIBCompliance,
       "ciscoIpRanBackHaulMIBComplianceRev1": ciscoIpRanBackHaulMIBComplianceRev1,
       "ciscoIpRanBackHaulMIBComplianceRev2": ciscoIpRanBackHaulMIBComplianceRev2,
       "ciscoIpRanBackHaulMIBComplianceRev3": ciscoIpRanBackHaulMIBComplianceRev3,
       "ciscoIpRanBackHaulMIBGroups": ciscoIpRanBackHaulMIBGroups,
       "ciscoIpRanBackHaulScalarsGroup": ciscoIpRanBackHaulScalarsGroup,
       "ciscoIpRanBackHaulConfigGroup": ciscoIpRanBackHaulConfigGroup,
       "ciscoIpRanBackHaulStatsGroup": ciscoIpRanBackHaulStatsGroup,
       "ciscoIpRanBackHaulAlarmGroup": ciscoIpRanBackHaulAlarmGroup,
       "ciscoIpRanBackHaulErrorsGroup": ciscoIpRanBackHaulErrorsGroup,
       "ciscoIpRanBackHaulHistoryGroup": ciscoIpRanBackHaulHistoryGroup,
       "ciscoIpRanBackHaulNotifGroup": ciscoIpRanBackHaulNotifGroup,
       "ciscoIpRanBackHaulShortHaulGroup": ciscoIpRanBackHaulShortHaulGroup,
       "ciscoIpRanBackHaulAlarmGroupSup1": ciscoIpRanBackHaulAlarmGroupSup1,
       "ciscoIpRanBackHaulScalarsGroupRev2": ciscoIpRanBackHaulScalarsGroupRev2,
       "ciscoIpRanBackHaulConfigGroupSup2": ciscoIpRanBackHaulConfigGroupSup2,
       "ciscoIpRanBackHaulHistoryGroupRev2": ciscoIpRanBackHaulHistoryGroupRev2,
       "ciscoIpRanBackHaulNotifGroupRev2": ciscoIpRanBackHaulNotifGroupRev2,
       "ciscoIpRanBackHaulCongestionGroup": ciscoIpRanBackHaulCongestionGroup,
       "ciscoIpRanBackHaulGsmErrorsGroup": ciscoIpRanBackHaulGsmErrorsGroup,
       "ciscoIpRanBackHaulUmtsErrorsGroup": ciscoIpRanBackHaulUmtsErrorsGroup,
       "ciscoIpRanBackHaulConfigGroupSup3": ciscoIpRanBackHaulConfigGroupSup3,
       "ciscoIpRanBackHaulHistoryGroupRev3": ciscoIpRanBackHaulHistoryGroupRev3}
)
