# SNMP MIB module (CISCO-PTP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PTP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:58:49 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoPtpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 760)
)
if mibBuilder.loadTexts:
    ciscoPtpMIB.setRevisions(
        ("2020-03-17 00:00",
         "2020-03-16 00:00",
         "2019-08-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPtpMIB.setLastUpdated("202003170000Z")
if mibBuilder.loadTexts:
    ciscoPtpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPtpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-<list>@cisco.com")
if mibBuilder.loadTexts:
    ciscoPtpMIB.setDescription("The MIB module for PTPv2 (IEEE1588 - 2008) Overview of PTPv2 (IEEE 1588-2008) This IEEE standard defines a protocol enabling precise synchronization of clocks in measurement and control systems implemented with packet-based networks, the IEEE Standard PTPv2 1588 (2008). This MIB does not address the standard IEEE 1588 (2002). The protocol is applicable to network elements communicating using IP. The protocol enables heterogeneous systems that include clocks of various inherent precision, resolution, and stability to synchronize to a grandmaster clock. The protocol supports system-wide synchronization accuracy in the sub-microsecond range with minimal network and local clock computing resources. The standard uses UDP/IP. It includes formal mechanisms for message extensions, higher sampling rates, correction for asymmetry, a clock type to reduce error accumulation in large topologies, and specifications on how to incorporate the resulting additional data into the synchronization protocol. The standard defines conformance and management capability also. MIB description This MIB is to support the Precision Timing Protocol (PTP) feature of Cisco System devices. Acronyms: ARB arbitrary BMC best master clock CAN Controller Area Network CP Communication Profile [according to IEC 61784-1:200710] CPF Communication Profile Family [according to IEC 61784-1:2007] DS Differentiated Service E2E End-to-End E2ETC End-to-End Transparent Clock EUI Extended Unique Identifier. FFO Fractional Frequency Offset GPS Global Positioning System IANA Internet Assigned Numbers Authority ICV Integrity Check Value ID Identification IPv4 Internet Protocol version 4 IPv6 Internet Protocol version 6 JD Julian Date JDN Julian Day Number MAC Media Access Control [according to IEEE Std 802.3-2005] MJD Modified Julian Day NIST National Institute of Standards and Technology (see www.nist.gov) NTP Network Time Protocol (see IETF RFC 1305 [B7]) OUI Organizational Unique Identifier(allocated by the IEEE) P2P Peer-to-Peer P2PTC Peer-To-Peer Transparent Clock PHY physical layer [according to IEEE Std 802.3-2005] POSIX Portable Operating System Interface (see ISO/IEC 9945:2003) PPS Pulse per Second PTP Precision Time Protocol SA Security Associations SNTP Simple Network Time Protocol SOF Start of Frame TAI International Atomic Time TC Traffic Class TC Transparent Clock TLV Type, Length, Value [according to IEEE Std 802.1AB] ToD Time of Day Synchronization ToS Type of Service UCMM UnConnect Message Manager UDP/IP User Datagram Protocol UTC Coordinated Universal Time References: [1] Precision clock synchronization protocol for networked measurement and control systems - IEC 61588 IEEE 1588(tm) Edition 2.0 2009-02 Definitions from [1] section 3.1 Accuracy: The mean of the time or frequency error between the clock under test and a perfect reference clock, over an ensemble of measurements. Stability is a measure of how the mean varies with respect to variables such as time, temperature, and so on. The precision is a measure of the deviation of the error from the mean. Atomic process: A process is atomic if the values of all inputs to the process are not permitted to change until all of the results of the process are instantiated, and the outputs of the process are not visible to other processes until the processing of each output is complete. Boundary clock: A clock that has multiple Precision Time Protocol(PTP) ports in a domain and maintains the timescale used in the domain. It may serve as the source of time, i.e., be a master clock, and may synchronize to another clock, i.e., be a slave clock. Boundary node clock: A clock that has multiple Precision Time Protocol(PTP) ports in a domain and maintains the timescale used in the domain. It differs from the boundary clock in that the clock roles can change. Clock: A node participating in the Precision Time Protocol (PTP) that is capable of providing a measurement of the passage of time since a defined epoch. Domain: A logical grouping of clocks that synchronize to each other using the protocol, but that are not necessarily synchronized to clocks in another domain. End-to-end transparent clock: A transparent clock that supports the use of the end-to-end delay measurement mechanism between slave clocks and the master clock. Each node must measure the residence time of PTP event messages and accumulate it in Correction Field. Epoch: The origin of a timescale. Event: An abstraction of the mechanism by which signals or conditions are generated and represented. Foreign master: An ordinary or boundary clock sending Announce messages to another clock that is not the current master recognized by the other clock. Grandmaster clock: Within a domain, a clock that is the ultimate source of time for clock synchronization using the protocol. Holdover: A clock previously synchronized/syntonized to another clock (normally a primary reference or a master clock) but now free-running based on its own internal oscillator, whose frequency is being adjusted using data acquired while it had been synchronized/syntonized to the other clock. It is said to be in holdover or in the holdover mode, as long as it is within its accuracy requirements. Link: A network segment between two Precision Time Protocol ports supporting the peer delay mechanism of this standard. The peer delay mechanism is designed to measure the propagation time over such a link. Management node: A device that configures and monitors clocks. Master clock: In the context of a single Precision Time Protocol communication path, a clock that is the source of time to which all other clocks on that path synchronize. Message timestamp point: A point within a Precision Time Protocol event message serving as a reference point in the message. A timestamp is defined by the instant a message timestamp point passes the reference plane of a clock. Multicast communication: A communication model in which each Precision Time Protocol message sent from any PTP port is capable of being received and processed by all PTP ports on the same PTP communication path. Node: A device that can issue or receive Precision Time Protocol communications on a network. One-step clock: A clock that provides time information using a single event message. On-pass support: Indicates that each node in the synchronization chain from master to slave can support IEEE-1588. Ordinary clock: A clock that has a single Precision Time Protocol port in a domain and maintains the timescale used in the domain. It may serve as a source of time, i.e., be a master clock, or may synchronize to another clock, i.e., be a slave clock. Parent clock: The master clock to which a clock is synchronized. Peer-to-peer transparent clock: A transparent clock that, in addition to providing Precision Time Protocol event transit time information, also provides corrections for the propagation delay of the link connected to the port receiving the PTP event message. In the presence of peer-to-peer transparent clocks, delay measurements between slave clocks and the master clock are performed using the peer-to-peer delay measurement mechanism. Phase change rate: The observed rate of change in the measured time with respect to the reference time. The phase change rate is equal to the fractional frequency offset between the measured frequency and the reference frequency. PortNumber: An index identifying a specific Precision Time Protocol port on a PTP node. Primary reference: A source of time and or frequency that is traceable to international standards. Profile: The set of allowed Precision Time Protocol features applicable to a device. Precision Time Protocol communication: Information used in the operation of the protocol, transmitted in a PTP message over a PTP communication path. Precision Time Protocol communication path: The signaling path portion of a particular network enabling direct communication among ordinary and boundary clocks. Precision Time Protocol node: PTP ordinary, boundary, or transparent clock or a device that generates or parses PTP messages. Precision Time Protocol port: A logical access point of a clock for PTP communications to the communications network. Recognized standard time source: A recognized standard time source is a source external to Precision Time Protocol that provides time and/or frequency as appropriate that is traceable to the international standards laboratories maintaining clocks that form the basis for the International Atomic Time and Universal Coordinated Time timescales. Examples of these are Global Positioning System, NTP, and National Institute of Standards and Technology (NIST) timeservers. Requestor: The port implementing the peer-to-peer delay mechanism that initiates the mechanism by sending a Pdelay_Req message. Responder: The port responding to the receipt of a Pdelay_Req message as part of the operation of the peer-to-peer delay mechanism. Synchronized clocks: Two clocks are synchronized to a specified uncertainty if they have the same epoch and their measurements of the time of a single event at an arbitrary time differ by no more than that uncertainty. Syntonized clocks: Two clocks are syntonized if the duration of the second is the same on both, which means the time as measured by each advances at the same rate. They may or may not share the same epoch. Time of Day: Timeout: A mechanism for terminating requested activity that, at least from the requester's perspective, does not complete within the specified time. Timescale: A linear measure of time from an epoch. Traceability: A property of the result of a measurement or the value of a standard whereby it can be related to stated references, usually national or international standards, through an unbroken chain of comparisons all having stated uncertainties. Translation device: A boundary clock or, in some cases, a transparent clock that translates the protocol messages between regions implementing different transport and messaging protocols, between different versions of IEEE Std 1588-2008/IEC 61588:2009, or different Precision Time Protocol profiles. transparent clock: A device that measures the time taken for a Precision Time Protocol event message to transit the device and provides this information to clocks receiving this PTP event message. Two-step clock: A clock that provides time information using the combination of an event message and a subsequent general message. The below table specifies the object formats of the various textual conventions used. Data type mapping Textual Convention SYNTAX -------------------- ------------------ --------------------- 5.3.2 TimeInterval ClockTimeInterval OCTET STRING(SIZE(1..255)) 5.3.3 Timestamp ClockTimestamp OCTET STRING(SIZE(6)) 5.3.4 ClockIdentity ClockIdentity OCTET STRING(SIZE(1..255)) 5.3.5 PortIdentity ClockPortNumber INTEGER(1..65535) 5.3.7 ClockQuality ClockQualityClassType Simple master-slave hierarchy [1] section 6.6.2.4 --------------- - Ordinary - - Clock(1) - - GrandMaster - -------M------- | 1 | -------S------------------------------- - Boundary - - Clock(1) - --------------M------------------M----- | | 2 3 | | -----S------ -------S------------------ - Ordinary - - Boundary - - Clock(2) - - Clock(2) - ------------ -----M-------------M------ | | 4 5 | | -----S------ -----S------ - Ordinary - - Ordinary - - Clock(3) - - Clock(4) - ------------ ------------ Grandmaster Boundary Clock(0-N) Ordinary Clocks(0-N) Ordinary Clocks(0-N) Relationship cardinality PTP system 1 : N PTP Clock PTP Clock 1 : 1 Domain PTP Clock 1 : N PTP Ports PTP Port N : N Physical Port (interface in IF-MIB) Transparent clock diagram from section 6.7.1.3 of [1] +----------------------------+ | Boundary clock - 1 | +----------------------------+ | | | | +-- A --+ B | | +---------------------+ | | Ordinary clock - 1| | +---------------------+ | +----------------------+ +--------------+ | End-to-end | | Ordinary |------------------| transparent clock- | | clock 1-1 | | 1 - 1 | +--------------+ +----------------------+ | | C | | +----------------------+ +--------------+ | End-to-end | | Ordinary |------------------| transparent clock- | | clock 1-2 | | 1 - 2 | +--------------+ +----------------------+ The MIB refers to the sections of the IEEE 1588 standard for reference. Throughout the MIB various secions from the standard are referenced")


# Types definitions


# TEXTUAL-CONVENTIONS



class ClockDomainType(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The Domain is identified by an integer, the domainNumber, in the range of 0 to 255. An integer value that is used to assign each PTP device to a particular domain. The following values define the valid domains. [1] Section 7.1 Domains Table 2 Value definition. --------- ------------------- 0 Default domain 1 Alternate domain 1 2 Alternate domain 2 3 Alternate domain 3 4 - 127 User-defined domains 128 - 255 Reserved"
    if mibBuilder.loadTexts:
        reference = "Section 7.1 Domains and Table 2 of [1]"


class ClockIdentity(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "The clock Identity is an 8-octet array and will be presented in the form of a character array. The value of the ClockIdentity should be taken from the IEEE EUI-64 individual assigned numbers as indicated in Section 7.5.2.2.2 of [1]. The EUI-64 address is divided into the following fields. OUI byte[0-2] Extension identifier bytes:[3-7] The clock identifier can be constructed from existing EUI-48 assignments and here is an abbreviated example extracted from section 7.5.2.2.2 [1]. Company EUI-48 = 0xACDE4823456716 EUI-64 = ACDE48FFFE23456716 It is important to note the IEEE Registration Authority has deprecated the use of MAC-48 in any new design."
    if mibBuilder.loadTexts:
        reference = "Section 7.5.2.2.1 from [1]"


class ClockIntervalBase2(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-128, 127),
    )

    if mibBuilder.loadTexts:
        description = "The interval included in message types Announce, Sync, Delay_Req, and Pdelay_Req as indicated in section 7.7.2.1 of [1]. The mean time interval between successive messages shall be represented as the logarithm to the base 2 of this time interval measured in seconds on the local clock of the device sending the message. The values of these logarithmic attributes shall be selected from integers in the range -128 to 127 subject to further limits established in an applicable PTP profile."
    if mibBuilder.loadTexts:
        reference = "Section 7.7.2.1 General interval specification of [1]"


class ClockMechanismType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              254)
        )
    )
    namedValues = NamedValues(
        *(("e2e", 1),
          ("p2p", 2),
          ("disabled", 254))
    )

    if mibBuilder.loadTexts:
        description = "The clock type based on whether End to End or peer to peer mechanisms are used. The mechanism used to calculate the Mean Path Delay as indicated in Table 9 of IEEE 1588-2008. Delay mechanism Value(hex) Specification E2E 01 The port is configured to use the delay request-response mechanism. P2P 02 The port is configured to use the peer delay mechanism. DISABLED FE The port does not implement the delay mechanism."
    if mibBuilder.loadTexts:
        reference = "Sections 8.2.5.4.4, 6.6.4 and 7.4.2 of [1]."


class ClockInstanceType(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The instance of the Clock of a given clock type in a given domain."


class ClockPortNumber(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "An index identifying a specific Precision Time Protocol (PTP) port on a PTP node."
    if mibBuilder.loadTexts:
        reference = "Section 7.5.2.3 Port Number and 5.3.5 of [1]"


class ClockPortState(TextualConvention, Integer32):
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
        *(("initializing", 1),
          ("faulty", 2),
          ("disabled", 3),
          ("listening", 4),
          ("preMaster", 5),
          ("master", 6),
          ("passive", 7),
          ("uncalibrated", 8),
          ("slave", 9))
    )

    if mibBuilder.loadTexts:
        description = "This is the value of the current state of the protocol engine associated with this port. Port state Value Description ----------------------------------------------------------- initializing 1 In this state a port initializes its data sets, hardware, and communication facilities. faulty 2 The fault state of the protocol. disabled 3 The port shall not place any messages on its communication path. listening 4 The port is waiting for the announceReceiptTimeout to expire or to receive an Announce message from a master. preMaster 5 The port shall behave in all respects as though it were in the MASTER state except that it shall not place any messages on its communication path except for Pdelay_Req, Pdelay_Resp, Pdelay_Resp_Follow_Up, signaling, or management messages. master 6 The port is behaving as a master port. passive 7 The port shall not place any messages on its communication path except for Pdelay_Req, Pdelay_Resp, Pdelay_Resp_Follow_Up, or signaling messages, or management messages that are a required response to another management message uncalibrated 8 The local port is preparing to synchronize to the master port. slave 9 The port is synchronizing to the selected master port."
    if mibBuilder.loadTexts:
        reference = "Section 8.2.5.3.1 portState and 9.2.5 of [1]"


class ClockProfileType(TextualConvention, Integer32):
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
        *(("default", 1),
          ("telecom", 2),
          ("vendorspecific", 3))
    )

    if mibBuilder.loadTexts:
        description = "Clock Profile used. From [1] section 3.1.30, Profile is the set of allowed Precision Time Protocol (PTP) features applicable to a device."
    if mibBuilder.loadTexts:
        reference = "Section 3.1.30 and 19.3 PTP profiles of [1]"


class ClockQualityAccuracyType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              32,
              33,
              34,
              35,
              36,
              37,
              38,
              39,
              40,
              41,
              42,
              43,
              44,
              45,
              46,
              47,
              48,
              49,
              254,
              255)
        )
    )
    namedValues = NamedValues(
        *(("reserved00", 1),
          ("nanoSecond25", 32),
          ("nanoSecond100", 33),
          ("nanoSecond250", 34),
          ("microSec1", 35),
          ("microSec2dot5", 36),
          ("microSec10", 37),
          ("microSec25", 38),
          ("microSec100", 39),
          ("microSec250", 40),
          ("milliSec1", 41),
          ("milliSec2dot5", 42),
          ("milliSec10", 43),
          ("milliSec25", 44),
          ("milliSec100", 45),
          ("milliSec250", 46),
          ("second1", 47),
          ("second10", 48),
          ("secondGreater10", 49),
          ("unknown", 254),
          ("reserved255", 255))
    )

    if mibBuilder.loadTexts:
        description = "The ClockQuality as specified in section 5.3.7, 7.6.2.5 and Table 6 of [1]. The following values are not represented in the enumerated values. 0x01-0x1F Reserved 0x32-0x7F Reserved It is important to note that section 7.1.1 RFC2578 allows for gaps and enumerate values to start with zero when indicated by the protocol."
    if mibBuilder.loadTexts:
        reference = "Section 5.3.7, 7.6.2.5 and Table 6 of [1]"


class ClockQualityClassType(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The ClockQuality as specified in section 5.3.7, 7.6.2.4 and Table 5 of [1]. Value Description ------ ---------------------------------------------------------- 0 Reserved to enable compatibility with future versions. 1-5 Reserved 6 Shall designate a clock that is synchronized to a primary reference time source. The timescale distributed shall be PTP. A clockClass 6 clock shall not be a slave to another clock in the domain. 7 Shall designate a clock that has previously been designated as clockClass 6 but that has lost the ability to synchronize to a primary reference time source and is in holdover mode and within holdover specifications. The timescale distributed shall be PTP. A clockClass 7 clock shall not be a slave to another clock in the domain. 8 Reserved. 9-10 Reserved to enable compatibility with future versions. 11-12 Reserved. 13 Shall designate a clock that is synchronized to an application-specific source of time. The timescale distributed shall be ARB. A clockClass 13 clock shall not be a slave to another clock in the domain. 14 Shall designate a clock that has previously been designated as clockClass 13 but that has lost the ability to synchronize to an application-specific source of time and is in holdover mode and within holdover specifications. The timescale distributed shall be ARB. A clockClass 14 clock shall not be a slave to another clock in the domain. 15-51 Reserved. 52 Degradation alternative A for a clock of clockClass 7 that is not within holdover specification. A clock of clockClass 52 shall not be a slave to another clock in the domain. 53-57 Reserved. 58 Degradation alternative A for a clock of clockClass 14 that is not within holdover specification. A clock of clockClass 58 shall not be a slave to another clock in the domain. 59-67 Reserved. 68-122 For use by alternate PTP profiles. 123-127 Reserved. 128-132 Reserved. 133-170 For use by alternate PTP profiles. 171-186 Reserved. 187 Degradation alternative B for a clock of clockClass 7 that is not within holdover specification. A clock of clockClass 187 may be a slave to another clock in the domain. 188-192 Reserved. 193 Degradation alternative B for a clock of clockClass 14 that is not within holdover specification. A clock of clockClass 193 may be a slave to another clock in the domain. 194-215 Reserved. 216-232 For use by alternate PTP profiles. 233-247 Reserved. 248 Default. This clockClass shall be used if none of the other clockClass definitions apply. 249-250 Reserved. 251 Reserved for version 1 compatibility; see Clause 18. 252-254 Reserved. 255 Shall be the clockClass of a slave-only clock; see 9.2.2."
    if mibBuilder.loadTexts:
        reference = "section 5.3.7, 7.6.2.4 and Table 5 of [1]."


class ClockRoleType(TextualConvention, Integer32):
    status = "current"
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

    if mibBuilder.loadTexts:
        description = "The Clock Role. The protocol generates a Master Slave relationship among the clocks in the system. Clock Role Value Description -------------------------------------------------------------- Master clock 1 A clock that is the source of time to which all other clocks on that path synchronize. Slave clock 2 A clock which synchronizes to another clock (master)."


class ClockStateType(TextualConvention, Integer32):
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
        *(("freerun", 1),
          ("holdover", 2),
          ("acquiring", 3),
          ("frequencyLocked", 4),
          ("phaseAligned", 5))
    )

    if mibBuilder.loadTexts:
        description = "The clock state returned by PTP engine. Clock State Value Description -------------------------------------------------------------- Freerun state 1 Applies to a slave device that is not locked to a master. This is the initial state a slave starts out with when it is not getting any PTP packets from the master or because of some other input error (erroneous packets, etc). Holdover state 2 In this state the slave device is locked to a master but communication with the master is lost or the timestamps in the ptp packets are incorrect. But since the slave was locked to the master, it can run with the same accuracy for sometime. The slave can continue to operate in this state for some time. If communication with the master is not restored for a while, the device is moved to the FREERUN state. Acquiring state 3 The slave device is receiving packets from a master and is trying to acquire a lock. Freq_locked state 4 Slave device is locked to the Master with respect to frequency, but not phase aligned Phase_aligned state 5 Locked to the master with respect to frequency and phase."


class ClockTimeSourceType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(16,
              32,
              48,
              64,
              80,
              96,
              144,
              160)
        )
    )
    namedValues = NamedValues(
        *(("atomicClock", 16),
          ("gps", 32),
          ("terrestrialRadio", 48),
          ("ptp", 64),
          ("ntp", 80),
          ("handSet", 96),
          ("other", 144),
          ("internalOsillator", 160))
    )

    if mibBuilder.loadTexts:
        description = "The ClockQuality as specified in section 5.3.7, 7.6.2.6 and Table 7 of [1]. The following values are not represented in the enumerated values. 0xF0-0xFE For use by alternate PTP profiles 0xFF Reserved It is important to note that section 7.1.1 RFC2578 allows for gaps and enumerate values to start with zero when indicated by the protocol."
    if mibBuilder.loadTexts:
        reference = "section 5.3.7, 7.6.2.6 and Table 7 of [1]."


class ClockTimeInterval(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention corresponds to the TimeInterval structure indicated in section 5.3.2 of [1]. It will be presented in the form of a character array. The TimeInterval type represents time intervals. struct TimeInterval { Integer64 scaledNanoseconds; }; The scaledNanoseconds member is the time interval expressed in units of nanoseconds and multiplied by 2**16. Positive or negative time intervals outside the maximum range of this data type shall be encoded as the largest positive and negative values of the data type, respectively. For example, 2.5 ns is expressed as 0000 0000 0002 8000 in Base16."
    if mibBuilder.loadTexts:
        reference = "Section 5.3.2 and setion 7.7.2.1 Timer interval specification of [1]"


class ClockTxModeType(TextualConvention, Integer32):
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
        *(("unicast", 1),
          ("multicast", 2),
          ("multicastmix", 3))
    )

    if mibBuilder.loadTexts:
        description = "Transmission mode. unicast. Using unicast commnuication channel. multicast. Using Multicast communication channel. multicast-mix. Using multicast-unicast communication channel"


class ClockType(TextualConvention, Integer32):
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
        *(("ordinaryClock", 1),
          ("boundaryClock", 2),
          ("transparentClock", 3),
          ("boundaryNode", 4))
    )

    if mibBuilder.loadTexts:
        description = "The clock types as defined in the MIB module description."
    if mibBuilder.loadTexts:
        reference = "section 6.5.1 of [1]."


# MIB Managed Objects in the order of their OIDs

_CiscoPtpMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoPtpMIBNotifs = _CiscoPtpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 0)
)
_CiscoPtpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPtpMIBObjects = _CiscoPtpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1)
)
_CiscoPtpMIBSystemInfo_ObjectIdentity = ObjectIdentity
ciscoPtpMIBSystemInfo = _CiscoPtpMIBSystemInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1)
)
_CPtpSystemTable_Object = MibTable
cPtpSystemTable = _CPtpSystemTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cPtpSystemTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpSystemTable.setDescription("Table of count information about the PTP system for all domains.")
_CPtpSystemEntry_Object = MibTableRow
cPtpSystemEntry = _CPtpSystemEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 1, 1)
)
cPtpSystemEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpInstanceIndex"),
)
if mibBuilder.loadTexts:
    cPtpSystemEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpSystemEntry.setDescription("An entry in the table, containing count information about a single domain. New row entries are added when the PTP clock for this domain is configured, while the unconfiguration of the PTP clock removes it.")
_CPtpDomainIndex_Type = ClockDomainType
_CPtpDomainIndex_Object = MibTableColumn
cPtpDomainIndex = _CPtpDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 1, 1, 1),
    _CPtpDomainIndex_Type()
)
cPtpDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices. The Clock Domain is a logical group of clocks and devices that synchronize with each other using the PTP protocol. 0 Default domain 1 Alternate domain 1 2 Alternate domain 2 3 Alternate domain 3 4 - 127 User-defined domains 128 - 255 Reserved")


class _CPtpInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpInstanceIndex_Object = MibTableColumn
cPtpInstanceIndex = _CPtpInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 1, 1, 2),
    _CPtpInstanceIndex_Type()
)
cPtpInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpInstanceIndex.setDescription("This object specifies the instance of the Clock for this domain.")
_CPtpDomainClockPortsTotal_Type = Gauge32
_CPtpDomainClockPortsTotal_Object = MibTableColumn
cPtpDomainClockPortsTotal = _CPtpDomainClockPortsTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 1, 1, 3),
    _CPtpDomainClockPortsTotal_Type()
)
cPtpDomainClockPortsTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpDomainClockPortsTotal.setStatus("current")
if mibBuilder.loadTexts:
    cPtpDomainClockPortsTotal.setUnits("ptp ports")
if mibBuilder.loadTexts:
    cPtpDomainClockPortsTotal.setDescription("This object specifies the total number of clock ports configured within a domain.")
_CPtpDomainClockPortPhysicalInterfacesTotal_Type = Gauge32
_CPtpDomainClockPortPhysicalInterfacesTotal_Object = MibTableColumn
cPtpDomainClockPortPhysicalInterfacesTotal = _CPtpDomainClockPortPhysicalInterfacesTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 1, 1, 4),
    _CPtpDomainClockPortPhysicalInterfacesTotal_Type()
)
cPtpDomainClockPortPhysicalInterfacesTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpDomainClockPortPhysicalInterfacesTotal.setStatus("current")
if mibBuilder.loadTexts:
    cPtpDomainClockPortPhysicalInterfacesTotal.setUnits("physical ports")
if mibBuilder.loadTexts:
    cPtpDomainClockPortPhysicalInterfacesTotal.setDescription("This object specifies the total number of clock port Physical interfaces configured within a domain instance for PTP communications.")
_CPtpSystemDomainTable_Object = MibTable
cPtpSystemDomainTable = _CPtpSystemDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cPtpSystemDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpSystemDomainTable.setDescription("Table of information about the PTP system for all clock modes -- ordinary, boundary or transparent.")
_CPtpSystemDomainEntry_Object = MibTableRow
cPtpSystemDomainEntry = _CPtpSystemDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 2, 1)
)
cPtpSystemDomainEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpSystemDomainClockTypeIndex"),
)
if mibBuilder.loadTexts:
    cPtpSystemDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpSystemDomainEntry.setDescription("An entry in the table, containing information about a single clock mode for the PTP system. A row entry gets added when PTP clocks are configured on the router.")
_CPtpSystemDomainClockTypeIndex_Type = ClockType
_CPtpSystemDomainClockTypeIndex_Object = MibTableColumn
cPtpSystemDomainClockTypeIndex = _CPtpSystemDomainClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 2, 1, 1),
    _CPtpSystemDomainClockTypeIndex_Type()
)
cPtpSystemDomainClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpSystemDomainClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpSystemDomainClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")
_CPtpSystemDomainTotals_Type = Gauge32
_CPtpSystemDomainTotals_Object = MibTableColumn
cPtpSystemDomainTotals = _CPtpSystemDomainTotals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 2, 1, 2),
    _CPtpSystemDomainTotals_Type()
)
cPtpSystemDomainTotals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpSystemDomainTotals.setStatus("current")
if mibBuilder.loadTexts:
    cPtpSystemDomainTotals.setUnits("domains")
if mibBuilder.loadTexts:
    cPtpSystemDomainTotals.setDescription("This object specifies the total number of PTP domains for this particular clock type configured in this node.")
_CPtpClockNodeTable_Object = MibTable
cPtpClockNodeTable = _CPtpClockNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cPtpClockNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockNodeTable.setDescription("Table of information about the PTP system for a given domain.")
_CPtpClockNodeEntry_Object = MibTableRow
cPtpClockNodeEntry = _CPtpClockNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1)
)
cPtpClockNodeEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockInstanceIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockNodeEntry.setDescription("An entry in the table, containing information about a single domain. A entry is added when a new PTP clock domain is configured on the router.")
_CPtpClockDomainIndex_Type = ClockDomainType
_CPtpClockDomainIndex_Object = MibTableColumn
cPtpClockDomainIndex = _CPtpClockDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 1),
    _CPtpClockDomainIndex_Type()
)
cPtpClockDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockTypeIndex_Type = ClockType
_CPtpClockTypeIndex_Object = MibTableColumn
cPtpClockTypeIndex = _CPtpClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 2),
    _CPtpClockTypeIndex_Type()
)
cPtpClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")


class _CPtpClockInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockInstanceIndex_Object = MibTableColumn
cPtpClockInstanceIndex = _CPtpClockInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 3),
    _CPtpClockInstanceIndex_Type()
)
cPtpClockInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockInstanceIndex.setDescription("This object specifies the instance of the Clock for this clock type for the given domain.")
_CPtpClockInput1ppsEnabled_Type = TruthValue
_CPtpClockInput1ppsEnabled_Object = MibTableColumn
cPtpClockInput1ppsEnabled = _CPtpClockInput1ppsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 4),
    _CPtpClockInput1ppsEnabled_Type()
)
cPtpClockInput1ppsEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockInput1ppsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockInput1ppsEnabled.setDescription("This object specifies whether the node is enabled for PTP input clocking using the 1pps interface.")
_CPtpClockInputFrequencyEnabled_Type = TruthValue
_CPtpClockInputFrequencyEnabled_Object = MibTableColumn
cPtpClockInputFrequencyEnabled = _CPtpClockInputFrequencyEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 5),
    _CPtpClockInputFrequencyEnabled_Type()
)
cPtpClockInputFrequencyEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockInputFrequencyEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockInputFrequencyEnabled.setDescription("This object specifies whether enabled for Frequency input using the 1.544 Mhz, 2.048 Mhz, or 10Mhz timing interface.")
_CPtpClockTODEnabled_Type = TruthValue
_CPtpClockTODEnabled_Object = MibTableColumn
cPtpClockTODEnabled = _CPtpClockTODEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 6),
    _CPtpClockTODEnabled_Type()
)
cPtpClockTODEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTODEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTODEnabled.setDescription("This object specifies whether the node is enabled for TOD.")
_CPtpClockOutput1ppsEnabled_Type = TruthValue
_CPtpClockOutput1ppsEnabled_Object = MibTableColumn
cPtpClockOutput1ppsEnabled = _CPtpClockOutput1ppsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 7),
    _CPtpClockOutput1ppsEnabled_Type()
)
cPtpClockOutput1ppsEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsEnabled.setDescription("This object specifies whether the node is enabled for PTP input clocking using the 1pps interface.")
_CPtpClockOutput1ppsOffsetEnabled_Type = TruthValue
_CPtpClockOutput1ppsOffsetEnabled_Object = MibTableColumn
cPtpClockOutput1ppsOffsetEnabled = _CPtpClockOutput1ppsOffsetEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 8),
    _CPtpClockOutput1ppsOffsetEnabled_Type()
)
cPtpClockOutput1ppsOffsetEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsOffsetEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsOffsetEnabled.setReference("section 11 Clock offset, path delay, residence time, and asymmetry corrections of [1]")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsOffsetEnabled.setDescription("This object specifies whether an offset is configured in order to compensate for a known phase error such as network asymmetry.")
_CPtpClockOutput1ppsOffsetValue_Type = Unsigned32
_CPtpClockOutput1ppsOffsetValue_Object = MibTableColumn
cPtpClockOutput1ppsOffsetValue = _CPtpClockOutput1ppsOffsetValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 9),
    _CPtpClockOutput1ppsOffsetValue_Type()
)
cPtpClockOutput1ppsOffsetValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsOffsetValue.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsOffsetValue.setDescription("This object specifies the fixed offset value configured to be added for the 1pps output.")
_CPtpClockOutput1ppsOffsetNegative_Type = TruthValue
_CPtpClockOutput1ppsOffsetNegative_Object = MibTableColumn
cPtpClockOutput1ppsOffsetNegative = _CPtpClockOutput1ppsOffsetNegative_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 10),
    _CPtpClockOutput1ppsOffsetNegative_Type()
)
cPtpClockOutput1ppsOffsetNegative.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsOffsetNegative.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsOffsetNegative.setDescription("This object specifies whether the added (fixed) offset to the 1pps output is negative or not. When object returns TRUE the offset is negative and when object returns FALSE the offset is positive.")
_CPtpClockInput1ppsInterface_Type = DisplayString
_CPtpClockInput1ppsInterface_Object = MibTableColumn
cPtpClockInput1ppsInterface = _CPtpClockInput1ppsInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 11),
    _CPtpClockInput1ppsInterface_Type()
)
cPtpClockInput1ppsInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockInput1ppsInterface.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockInput1ppsInterface.setDescription("This object specifies the 1pps interface used for PTP input clocking.")
_CPtpClockOutput1ppsInterface_Type = DisplayString
_CPtpClockOutput1ppsInterface_Object = MibTableColumn
cPtpClockOutput1ppsInterface = _CPtpClockOutput1ppsInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 12),
    _CPtpClockOutput1ppsInterface_Type()
)
cPtpClockOutput1ppsInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsInterface.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockOutput1ppsInterface.setDescription("This object specifies the 1pps interface used for PTP output clocking.")
_CPtpClockTODInterface_Type = DisplayString
_CPtpClockTODInterface_Object = MibTableColumn
cPtpClockTODInterface = _CPtpClockTODInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 3, 1, 13),
    _CPtpClockTODInterface_Type()
)
cPtpClockTODInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTODInterface.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTODInterface.setDescription("This object specifies the interface used for PTP TOD.")
_CPtpSystemProfile_Type = ClockProfileType
_CPtpSystemProfile_Object = MibScalar
cPtpSystemProfile = _CPtpSystemProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 1, 4),
    _CPtpSystemProfile_Type()
)
cPtpSystemProfile.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpSystemProfile.setStatus("current")
if mibBuilder.loadTexts:
    cPtpSystemProfile.setReference("Section 19.3 PTP profiles of [1]")
if mibBuilder.loadTexts:
    cPtpSystemProfile.setDescription("This object specifies the PTP Profile implemented on the system.")
_CiscoPtpMIBClockInfo_ObjectIdentity = ObjectIdentity
ciscoPtpMIBClockInfo = _CiscoPtpMIBClockInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2)
)
_CPtpClockCurrentDSTable_Object = MibTable
cPtpClockCurrentDSTable = _CPtpClockCurrentDSTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cPtpClockCurrentDSTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSTable.setDescription("Table of information about the PTP clock Current Datasets for all domains.")
_CPtpClockCurrentDSEntry_Object = MibTableRow
cPtpClockCurrentDSEntry = _CPtpClockCurrentDSEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 1, 1)
)
cPtpClockCurrentDSEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockCurrentDSDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockCurrentDSClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockCurrentDSInstanceIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockCurrentDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSEntry.setReference("1588 Version 2.0 Section 8.2.2 currentDS data set member specifications of [1]")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSEntry.setDescription("An entry in the table, containing information about a single PTP clock Current Datasets for a domain.")
_CPtpClockCurrentDSDomainIndex_Type = ClockDomainType
_CPtpClockCurrentDSDomainIndex_Object = MibTableColumn
cPtpClockCurrentDSDomainIndex = _CPtpClockCurrentDSDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 1, 1, 1),
    _CPtpClockCurrentDSDomainIndex_Type()
)
cPtpClockCurrentDSDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockCurrentDSClockTypeIndex_Type = ClockType
_CPtpClockCurrentDSClockTypeIndex_Object = MibTableColumn
cPtpClockCurrentDSClockTypeIndex = _CPtpClockCurrentDSClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 1, 1, 2),
    _CPtpClockCurrentDSClockTypeIndex_Type()
)
cPtpClockCurrentDSClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")


class _CPtpClockCurrentDSInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockCurrentDSInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockCurrentDSInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockCurrentDSInstanceIndex_Object = MibTableColumn
cPtpClockCurrentDSInstanceIndex = _CPtpClockCurrentDSInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 1, 1, 3),
    _CPtpClockCurrentDSInstanceIndex_Type()
)
cPtpClockCurrentDSInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")
_CPtpClockCurrentDSStepsRemoved_Type = Counter32
_CPtpClockCurrentDSStepsRemoved_Object = MibTableColumn
cPtpClockCurrentDSStepsRemoved = _CPtpClockCurrentDSStepsRemoved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 1, 1, 4),
    _CPtpClockCurrentDSStepsRemoved_Type()
)
cPtpClockCurrentDSStepsRemoved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSStepsRemoved.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSStepsRemoved.setUnits("steps")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSStepsRemoved.setReference("1588 Version 2.0 Section 8.2.2.2 stepsRemoved")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSStepsRemoved.setDescription("The current clock dataset StepsRemoved value. This object specifies the distance measured by the number of Boundary clocks between the local clock and the Foreign master as indicated in the stepsRemoved field of Announce messages.")
_CPtpClockCurrentDSOffsetFromMaster_Type = ClockTimeInterval
_CPtpClockCurrentDSOffsetFromMaster_Object = MibTableColumn
cPtpClockCurrentDSOffsetFromMaster = _CPtpClockCurrentDSOffsetFromMaster_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 1, 1, 5),
    _CPtpClockCurrentDSOffsetFromMaster_Type()
)
cPtpClockCurrentDSOffsetFromMaster.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSOffsetFromMaster.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSOffsetFromMaster.setUnits("Time Interval")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSOffsetFromMaster.setReference("1588 Version 2.0 Section 8.2.2.3 of [1]")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSOffsetFromMaster.setDescription("This object specifies the current clock dataset ClockOffset value. The value of the computation of the offset in time between a slave and a master clock.")
_CPtpClockCurrentDSMeanPathDelay_Type = ClockTimeInterval
_CPtpClockCurrentDSMeanPathDelay_Object = MibTableColumn
cPtpClockCurrentDSMeanPathDelay = _CPtpClockCurrentDSMeanPathDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 1, 1, 6),
    _CPtpClockCurrentDSMeanPathDelay_Type()
)
cPtpClockCurrentDSMeanPathDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSMeanPathDelay.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSMeanPathDelay.setReference("1588 Version 2.0 Section 8.2.2.4 mean path delay")
if mibBuilder.loadTexts:
    cPtpClockCurrentDSMeanPathDelay.setDescription("This object specifies the current clock dataset MeanPathDelay value. The mean path delay between a pair of ports as measure by the delay request-response mechanism.")
_CPtpClockParentDSTable_Object = MibTable
cPtpClockParentDSTable = _CPtpClockParentDSTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cPtpClockParentDSTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSTable.setDescription("Table of information about the PTP clock Parent Datasets for all domains.")
_CPtpClockParentDSEntry_Object = MibTableRow
cPtpClockParentDSEntry = _CPtpClockParentDSEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1)
)
cPtpClockParentDSEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockParentDSDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockParentDSClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockParentDSInstanceIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockParentDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSEntry.setReference("Section 8.2.3 parentDS data set member specifications of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSEntry.setDescription("An entry in the table, containing information about a single PTP clock Parent Datasets for a domain.")
_CPtpClockParentDSDomainIndex_Type = ClockDomainType
_CPtpClockParentDSDomainIndex_Object = MibTableColumn
cPtpClockParentDSDomainIndex = _CPtpClockParentDSDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 1),
    _CPtpClockParentDSDomainIndex_Type()
)
cPtpClockParentDSDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockParentDSDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockParentDSClockTypeIndex_Type = ClockType
_CPtpClockParentDSClockTypeIndex_Object = MibTableColumn
cPtpClockParentDSClockTypeIndex = _CPtpClockParentDSClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 2),
    _CPtpClockParentDSClockTypeIndex_Type()
)
cPtpClockParentDSClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockParentDSClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")


class _CPtpClockParentDSInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockParentDSInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockParentDSInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockParentDSInstanceIndex_Object = MibTableColumn
cPtpClockParentDSInstanceIndex = _CPtpClockParentDSInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 3),
    _CPtpClockParentDSInstanceIndex_Type()
)
cPtpClockParentDSInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockParentDSInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")
_CPtpClockParentDSParentPortIdentity_Type = OctetString
_CPtpClockParentDSParentPortIdentity_Object = MibTableColumn
cPtpClockParentDSParentPortIdentity = _CPtpClockParentDSParentPortIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 4),
    _CPtpClockParentDSParentPortIdentity_Type()
)
cPtpClockParentDSParentPortIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSParentPortIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSParentPortIdentity.setReference("section 8.2.3.2 parentDS.parentPortIdentity of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSParentPortIdentity.setDescription("This object specifies the value of portIdentity of the port on the master that issues the Sync messages used in synchronizing this clock.")
_CPtpClockParentDSParentStats_Type = TruthValue
_CPtpClockParentDSParentStats_Object = MibTableColumn
cPtpClockParentDSParentStats = _CPtpClockParentDSParentStats_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 5),
    _CPtpClockParentDSParentStats_Type()
)
cPtpClockParentDSParentStats.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSParentStats.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSParentStats.setReference("section 8.2.3.3 parentDS.parentStats of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSParentStats.setDescription("This object specifies the Parent Dataset ParentStats value. This value indicates whether the values of ParentDSOffset and ParentDSClockPhChRate have been measured and are valid. A TRUE value shall indicate valid data.")


class _CPtpClockParentDSOffset_Type(ClockIntervalBase2):
    """Custom type cPtpClockParentDSOffset based on ClockIntervalBase2"""
    subtypeSpec = ClockIntervalBase2.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-128, 127),
    )


_CPtpClockParentDSOffset_Type.__name__ = "ClockIntervalBase2"
_CPtpClockParentDSOffset_Object = MibTableColumn
cPtpClockParentDSOffset = _CPtpClockParentDSOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 6),
    _CPtpClockParentDSOffset_Type()
)
cPtpClockParentDSOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSOffset.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSOffset.setReference("section 8.2.3.4 parentDS.observedParentOffsetScaledLogVariance [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSOffset.setDescription("This object specifies the Parent Dataset ParentOffsetScaledLogVariance value. This value is the variance of the parent clocks phase as measured by the local clock.")
_CPtpClockParentDSClockPhChRate_Type = Integer32
_CPtpClockParentDSClockPhChRate_Object = MibTableColumn
cPtpClockParentDSClockPhChRate = _CPtpClockParentDSClockPhChRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 7),
    _CPtpClockParentDSClockPhChRate_Type()
)
cPtpClockParentDSClockPhChRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSClockPhChRate.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSClockPhChRate.setReference("section 8.2.3.5 parentDS.observedParentClockPhaseChangeRate of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSClockPhChRate.setDescription("This object specifies the clock's parent dataset ParentClockPhaseChangeRate value. This value is an estimate of the parent clocks phase change rate as measured by the slave clock.")
_CPtpClockParentDSGMClockIdentity_Type = ClockIdentity
_CPtpClockParentDSGMClockIdentity_Object = MibTableColumn
cPtpClockParentDSGMClockIdentity = _CPtpClockParentDSGMClockIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 8),
    _CPtpClockParentDSGMClockIdentity_Type()
)
cPtpClockParentDSGMClockIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockIdentity.setReference("section 8.2.3.6 parentDS.grandmasterIdentity of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockIdentity.setDescription("This object specifies the parent dataset Grandmaster clock identity.")
_CPtpClockParentDSGMClockPriority1_Type = Integer32
_CPtpClockParentDSGMClockPriority1_Object = MibTableColumn
cPtpClockParentDSGMClockPriority1 = _CPtpClockParentDSGMClockPriority1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 9),
    _CPtpClockParentDSGMClockPriority1_Type()
)
cPtpClockParentDSGMClockPriority1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockPriority1.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockPriority1.setReference("section 8.2.3.8 parentDS.grandmasterPriority1 of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockPriority1.setDescription("This object specifies the parent dataset Grandmaster clock priority1.")
_CPtpClockParentDSGMClockPriority2_Type = Integer32
_CPtpClockParentDSGMClockPriority2_Object = MibTableColumn
cPtpClockParentDSGMClockPriority2 = _CPtpClockParentDSGMClockPriority2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 10),
    _CPtpClockParentDSGMClockPriority2_Type()
)
cPtpClockParentDSGMClockPriority2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockPriority2.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockPriority2.setReference("section 8.2.3.9 parentDS.grandmasterPriority2 of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockPriority2.setDescription("This object specifies the parent dataset grandmaster clock priority2.")


class _CPtpClockParentDSGMClockQualityClass_Type(ClockQualityClassType):
    """Custom type cPtpClockParentDSGMClockQualityClass based on ClockQualityClassType"""
    subtypeSpec = ClockQualityClassType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockParentDSGMClockQualityClass_Type.__name__ = "ClockQualityClassType"
_CPtpClockParentDSGMClockQualityClass_Object = MibTableColumn
cPtpClockParentDSGMClockQualityClass = _CPtpClockParentDSGMClockQualityClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 11),
    _CPtpClockParentDSGMClockQualityClass_Type()
)
cPtpClockParentDSGMClockQualityClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockQualityClass.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockQualityClass.setReference("section 8.2.3.7 parentDS.grandmasterClockQuality of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockQualityClass.setDescription("This object specifies the parent dataset grandmaster clock quality class.")
_CPtpClockParentDSGMClockQualityAccuracy_Type = ClockQualityAccuracyType
_CPtpClockParentDSGMClockQualityAccuracy_Object = MibTableColumn
cPtpClockParentDSGMClockQualityAccuracy = _CPtpClockParentDSGMClockQualityAccuracy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 12),
    _CPtpClockParentDSGMClockQualityAccuracy_Type()
)
cPtpClockParentDSGMClockQualityAccuracy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockQualityAccuracy.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockQualityAccuracy.setReference("section 8.2.3.7 parentDS.grandmasterClockQuality of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockQualityAccuracy.setDescription("This object specifies the parent dataset grandmaster clock quality accuracy.")
_CPtpClockParentDSGMClockQualityOffset_Type = Unsigned32
_CPtpClockParentDSGMClockQualityOffset_Object = MibTableColumn
cPtpClockParentDSGMClockQualityOffset = _CPtpClockParentDSGMClockQualityOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 2, 1, 13),
    _CPtpClockParentDSGMClockQualityOffset_Type()
)
cPtpClockParentDSGMClockQualityOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockQualityOffset.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockQualityOffset.setReference("section 8.2.3.7 parentDS.grandmasterClockQuality of [1]")
if mibBuilder.loadTexts:
    cPtpClockParentDSGMClockQualityOffset.setDescription("This object specifies the parent dataset grandmaster clock quality offset.")
_CPtpClockDefaultDSTable_Object = MibTable
cPtpClockDefaultDSTable = _CPtpClockDefaultDSTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cPtpClockDefaultDSTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSTable.setDescription("Table of information about the PTP clock Default Datasets for all domains.")
_CPtpClockDefaultDSEntry_Object = MibTableRow
cPtpClockDefaultDSEntry = _CPtpClockDefaultDSEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1)
)
cPtpClockDefaultDSEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockDefaultDSDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockDefaultDSClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockDefaultDSInstanceIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockDefaultDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSEntry.setDescription("An entry in the table, containing information about a single PTP clock Default Datasets for a domain.")
_CPtpClockDefaultDSDomainIndex_Type = ClockDomainType
_CPtpClockDefaultDSDomainIndex_Object = MibTableColumn
cPtpClockDefaultDSDomainIndex = _CPtpClockDefaultDSDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 1),
    _CPtpClockDefaultDSDomainIndex_Type()
)
cPtpClockDefaultDSDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockDefaultDSClockTypeIndex_Type = ClockType
_CPtpClockDefaultDSClockTypeIndex_Object = MibTableColumn
cPtpClockDefaultDSClockTypeIndex = _CPtpClockDefaultDSClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 2),
    _CPtpClockDefaultDSClockTypeIndex_Type()
)
cPtpClockDefaultDSClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")


class _CPtpClockDefaultDSInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockDefaultDSInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockDefaultDSInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockDefaultDSInstanceIndex_Object = MibTableColumn
cPtpClockDefaultDSInstanceIndex = _CPtpClockDefaultDSInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 3),
    _CPtpClockDefaultDSInstanceIndex_Type()
)
cPtpClockDefaultDSInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")
_CPtpClockDefaultDSTwoStepFlag_Type = TruthValue
_CPtpClockDefaultDSTwoStepFlag_Object = MibTableColumn
cPtpClockDefaultDSTwoStepFlag = _CPtpClockDefaultDSTwoStepFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 4),
    _CPtpClockDefaultDSTwoStepFlag_Type()
)
cPtpClockDefaultDSTwoStepFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSTwoStepFlag.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSTwoStepFlag.setDescription("This object specifies whether the Two Step process is used.")
_CPtpClockDefaultDSClockIdentity_Type = ClockIdentity
_CPtpClockDefaultDSClockIdentity_Object = MibTableColumn
cPtpClockDefaultDSClockIdentity = _CPtpClockDefaultDSClockIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 5),
    _CPtpClockDefaultDSClockIdentity_Type()
)
cPtpClockDefaultDSClockIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSClockIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSClockIdentity.setDescription("This object specifies the default Datasets clock identity.")
_CPtpClockDefaultDSPriority1_Type = Integer32
_CPtpClockDefaultDSPriority1_Object = MibTableColumn
cPtpClockDefaultDSPriority1 = _CPtpClockDefaultDSPriority1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 6),
    _CPtpClockDefaultDSPriority1_Type()
)
cPtpClockDefaultDSPriority1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSPriority1.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSPriority1.setDescription("This object specifies the default Datasets clock Priority1.")
_CPtpClockDefaultDSPriority2_Type = Integer32
_CPtpClockDefaultDSPriority2_Object = MibTableColumn
cPtpClockDefaultDSPriority2 = _CPtpClockDefaultDSPriority2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 7),
    _CPtpClockDefaultDSPriority2_Type()
)
cPtpClockDefaultDSPriority2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSPriority2.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSPriority2.setDescription("This object specifies the default Datasets clock Priority2.")
_CPtpClockDefaultDSSlaveOnly_Type = TruthValue
_CPtpClockDefaultDSSlaveOnly_Object = MibTableColumn
cPtpClockDefaultDSSlaveOnly = _CPtpClockDefaultDSSlaveOnly_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 8),
    _CPtpClockDefaultDSSlaveOnly_Type()
)
cPtpClockDefaultDSSlaveOnly.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSSlaveOnly.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSSlaveOnly.setDescription("Whether the SlaveOnly flag is set.")


class _CPtpClockDefaultDSQualityClass_Type(ClockQualityClassType):
    """Custom type cPtpClockDefaultDSQualityClass based on ClockQualityClassType"""
    subtypeSpec = ClockQualityClassType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockDefaultDSQualityClass_Type.__name__ = "ClockQualityClassType"
_CPtpClockDefaultDSQualityClass_Object = MibTableColumn
cPtpClockDefaultDSQualityClass = _CPtpClockDefaultDSQualityClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 9),
    _CPtpClockDefaultDSQualityClass_Type()
)
cPtpClockDefaultDSQualityClass.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSQualityClass.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSQualityClass.setDescription("This object specifies the default dataset Quality Class.")
_CPtpClockDefaultDSQualityAccuracy_Type = ClockQualityAccuracyType
_CPtpClockDefaultDSQualityAccuracy_Object = MibTableColumn
cPtpClockDefaultDSQualityAccuracy = _CPtpClockDefaultDSQualityAccuracy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 10),
    _CPtpClockDefaultDSQualityAccuracy_Type()
)
cPtpClockDefaultDSQualityAccuracy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSQualityAccuracy.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSQualityAccuracy.setDescription("This object specifies the default dataset Quality Accurarcy.")
_CPtpClockDefaultDSQualityOffset_Type = Integer32
_CPtpClockDefaultDSQualityOffset_Object = MibTableColumn
cPtpClockDefaultDSQualityOffset = _CPtpClockDefaultDSQualityOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 3, 1, 11),
    _CPtpClockDefaultDSQualityOffset_Type()
)
cPtpClockDefaultDSQualityOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSQualityOffset.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockDefaultDSQualityOffset.setDescription("This object specifies the default dataset Quality offset.")
_CPtpClockRunningTable_Object = MibTable
cPtpClockRunningTable = _CPtpClockRunningTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 4)
)
if mibBuilder.loadTexts:
    cPtpClockRunningTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockRunningTable.setDescription("Table of information about the PTP clock Running Datasets for all domains.")
_CPtpClockRunningEntry_Object = MibTableRow
cPtpClockRunningEntry = _CPtpClockRunningEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 4, 1)
)
cPtpClockRunningEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockRunningDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockRunningClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockRunningInstanceIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockRunningEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockRunningEntry.setDescription("An entry in the table, containing information about a single PTP clock running Datasets for a domain.")
_CPtpClockRunningDomainIndex_Type = ClockDomainType
_CPtpClockRunningDomainIndex_Object = MibTableColumn
cPtpClockRunningDomainIndex = _CPtpClockRunningDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 4, 1, 1),
    _CPtpClockRunningDomainIndex_Type()
)
cPtpClockRunningDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockRunningDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockRunningDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockRunningClockTypeIndex_Type = ClockType
_CPtpClockRunningClockTypeIndex_Object = MibTableColumn
cPtpClockRunningClockTypeIndex = _CPtpClockRunningClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 4, 1, 2),
    _CPtpClockRunningClockTypeIndex_Type()
)
cPtpClockRunningClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockRunningClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockRunningClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")


class _CPtpClockRunningInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockRunningInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockRunningInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockRunningInstanceIndex_Object = MibTableColumn
cPtpClockRunningInstanceIndex = _CPtpClockRunningInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 4, 1, 3),
    _CPtpClockRunningInstanceIndex_Type()
)
cPtpClockRunningInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockRunningInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockRunningInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")
_CPtpClockRunningState_Type = ClockStateType
_CPtpClockRunningState_Object = MibTableColumn
cPtpClockRunningState = _CPtpClockRunningState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 4, 1, 4),
    _CPtpClockRunningState_Type()
)
cPtpClockRunningState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockRunningState.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockRunningState.setDescription("This object specifies the Clock state returned by PTP engine which was described earlier. Freerun state. Applies to a slave device that is not locked to a master. This is the initial state a slave starts out with when it is not getting any PTP packets from the master or because of some other input error (erroneous packets, etc). Holdover state. In this state the slave device is locked to a master but communication with the master is lost or the timestamps in the ptp packets are incorrect. But since the slave was locked to the master, it can run with the same accuracy for sometime. The slave can continue to operate in this state for some time. If communication with the master is not restored for a while, the device is moved to the FREERUN state. Acquiring state. The slave device is receiving packets from a master and is trying to acquire a lock. Freq_locked state. Slave device is locked to the Master with respect to frequency, but not phase aligned Phase_aligned state. Locked to the master with respect to frequency and phase.")
_CPtpClockRunningPacketsSent_Type = Counter64
_CPtpClockRunningPacketsSent_Object = MibTableColumn
cPtpClockRunningPacketsSent = _CPtpClockRunningPacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 4, 1, 5),
    _CPtpClockRunningPacketsSent_Type()
)
cPtpClockRunningPacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockRunningPacketsSent.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockRunningPacketsSent.setDescription("This object specifies the total number of all packet Unicast and multicast that have been sent out for this clock in this domain for this type.")
_CPtpClockRunningPacketsReceived_Type = Counter64
_CPtpClockRunningPacketsReceived_Object = MibTableColumn
cPtpClockRunningPacketsReceived = _CPtpClockRunningPacketsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 4, 1, 6),
    _CPtpClockRunningPacketsReceived_Type()
)
cPtpClockRunningPacketsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockRunningPacketsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockRunningPacketsReceived.setDescription("This object specifies the total number of all packet Unicast and multicast that have been received for this clock in this domain for this type.")
_CPtpClockTimePropertiesDSTable_Object = MibTable
cPtpClockTimePropertiesDSTable = _CPtpClockTimePropertiesDSTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5)
)
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSTable.setDescription("Table of information about the PTP clock Timeproperties Datasets for all domains.")
_CPtpClockTimePropertiesDSEntry_Object = MibTableRow
cPtpClockTimePropertiesDSEntry = _CPtpClockTimePropertiesDSEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1)
)
cPtpClockTimePropertiesDSEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockTimePropertiesDSDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockTimePropertiesDSClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockTimePropertiesDSInstanceIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSEntry.setReference("Section 8.2.4 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSEntry.setDescription("An entry in the table, containing information about a single PTP clock timeproperties Datasets for a domain.")
_CPtpClockTimePropertiesDSDomainIndex_Type = ClockDomainType
_CPtpClockTimePropertiesDSDomainIndex_Object = MibTableColumn
cPtpClockTimePropertiesDSDomainIndex = _CPtpClockTimePropertiesDSDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 1),
    _CPtpClockTimePropertiesDSDomainIndex_Type()
)
cPtpClockTimePropertiesDSDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockTimePropertiesDSClockTypeIndex_Type = ClockType
_CPtpClockTimePropertiesDSClockTypeIndex_Object = MibTableColumn
cPtpClockTimePropertiesDSClockTypeIndex = _CPtpClockTimePropertiesDSClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 2),
    _CPtpClockTimePropertiesDSClockTypeIndex_Type()
)
cPtpClockTimePropertiesDSClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")


class _CPtpClockTimePropertiesDSInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockTimePropertiesDSInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockTimePropertiesDSInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockTimePropertiesDSInstanceIndex_Object = MibTableColumn
cPtpClockTimePropertiesDSInstanceIndex = _CPtpClockTimePropertiesDSInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 3),
    _CPtpClockTimePropertiesDSInstanceIndex_Type()
)
cPtpClockTimePropertiesDSInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")
_CPtpClockTimePropertiesDSCurrentUTCOffsetValid_Type = TruthValue
_CPtpClockTimePropertiesDSCurrentUTCOffsetValid_Object = MibTableColumn
cPtpClockTimePropertiesDSCurrentUTCOffsetValid = _CPtpClockTimePropertiesDSCurrentUTCOffsetValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 4),
    _CPtpClockTimePropertiesDSCurrentUTCOffsetValid_Type()
)
cPtpClockTimePropertiesDSCurrentUTCOffsetValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSCurrentUTCOffsetValid.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSCurrentUTCOffsetValid.setReference("Section 8.2.4.2 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSCurrentUTCOffsetValid.setDescription("This object specifies the timeproperties dataset value of whether current UTC offset is valid.")
_CPtpClockTimePropertiesDSCurrentUTCOffset_Type = Integer32
_CPtpClockTimePropertiesDSCurrentUTCOffset_Object = MibTableColumn
cPtpClockTimePropertiesDSCurrentUTCOffset = _CPtpClockTimePropertiesDSCurrentUTCOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 5),
    _CPtpClockTimePropertiesDSCurrentUTCOffset_Type()
)
cPtpClockTimePropertiesDSCurrentUTCOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSCurrentUTCOffset.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSCurrentUTCOffset.setReference("Section 8.2.4.3 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSCurrentUTCOffset.setDescription("This object specifies the timeproperties dataset value of current UTC offset. In PTP systems whose epoch is the PTP epoch, the value of timePropertiesDS.currentUtcOffset is the offset between TAI and UTC; otherwise the value has no meaning. The value shall be in units of seconds. The initialization value shall be selected as follows: a) If the timePropertiesDS.ptpTimescale (see 8.2.4.8) is TRUE, the value is the value obtained from a primary reference if the value is known at the time of initialization, else. b) The value shall be the current number of leap seconds (7.2.3) when the node is designed.")
_CPtpClockTimePropertiesDSLeap59_Type = TruthValue
_CPtpClockTimePropertiesDSLeap59_Object = MibTableColumn
cPtpClockTimePropertiesDSLeap59 = _CPtpClockTimePropertiesDSLeap59_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 6),
    _CPtpClockTimePropertiesDSLeap59_Type()
)
cPtpClockTimePropertiesDSLeap59.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSLeap59.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSLeap59.setReference("Section 8.2.4.4 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSLeap59.setDescription("This object specifies the Leap59 value in the clock Current Dataset.")
_CPtpClockTimePropertiesDSLeap61_Type = TruthValue
_CPtpClockTimePropertiesDSLeap61_Object = MibTableColumn
cPtpClockTimePropertiesDSLeap61 = _CPtpClockTimePropertiesDSLeap61_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 7),
    _CPtpClockTimePropertiesDSLeap61_Type()
)
cPtpClockTimePropertiesDSLeap61.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSLeap61.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSLeap61.setReference("Section 8.2.4.5 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSLeap61.setDescription("This object specifies the Leap61 value in the clock Current Dataset.")
_CPtpClockTimePropertiesDSTimeTraceable_Type = TruthValue
_CPtpClockTimePropertiesDSTimeTraceable_Object = MibTableColumn
cPtpClockTimePropertiesDSTimeTraceable = _CPtpClockTimePropertiesDSTimeTraceable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 8),
    _CPtpClockTimePropertiesDSTimeTraceable_Type()
)
cPtpClockTimePropertiesDSTimeTraceable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSTimeTraceable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSTimeTraceable.setReference("Section 8.2.4.6 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSTimeTraceable.setDescription("This object specifies the Timetraceable value in the clock Current Dataset.")
_CPtpClockTimePropertiesDSFreqTraceable_Type = TruthValue
_CPtpClockTimePropertiesDSFreqTraceable_Object = MibTableColumn
cPtpClockTimePropertiesDSFreqTraceable = _CPtpClockTimePropertiesDSFreqTraceable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 9),
    _CPtpClockTimePropertiesDSFreqTraceable_Type()
)
cPtpClockTimePropertiesDSFreqTraceable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSFreqTraceable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSFreqTraceable.setReference("Section 8.2.4.7 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSFreqTraceable.setDescription("This object specifies the Frequency Traceable value in the clock Current Dataset.")
_CPtpClockTimePropertiesDSPTPTimescale_Type = TruthValue
_CPtpClockTimePropertiesDSPTPTimescale_Object = MibTableColumn
cPtpClockTimePropertiesDSPTPTimescale = _CPtpClockTimePropertiesDSPTPTimescale_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 10),
    _CPtpClockTimePropertiesDSPTPTimescale_Type()
)
cPtpClockTimePropertiesDSPTPTimescale.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSPTPTimescale.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSPTPTimescale.setReference("Section 8.2.4.8 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSPTPTimescale.setDescription("This object specifies the PTP Timescale value in the clock Current Dataset.")
_CPtpClockTimePropertiesDSSource_Type = ClockTimeSourceType
_CPtpClockTimePropertiesDSSource_Object = MibTableColumn
cPtpClockTimePropertiesDSSource = _CPtpClockTimePropertiesDSSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 5, 1, 11),
    _CPtpClockTimePropertiesDSSource_Type()
)
cPtpClockTimePropertiesDSSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSSource.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSSource.setReference("Section 8.2.4.9 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTimePropertiesDSSource.setDescription("This object specifies the Timesource value in the clock Current Dataset.")
_CPtpClockTransDefaultDSTable_Object = MibTable
cPtpClockTransDefaultDSTable = _CPtpClockTransDefaultDSTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 6)
)
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSTable.setDescription("Table of information about the PTP Transparent clock Default Datasets for all domains.")
_CPtpClockTransDefaultDSEntry_Object = MibTableRow
cPtpClockTransDefaultDSEntry = _CPtpClockTransDefaultDSEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 6, 1)
)
cPtpClockTransDefaultDSEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockTransDefaultDSDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockTransDefaultDSInstanceIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSEntry.setReference("Section 8.3.2 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSEntry.setDescription("An entry in the table, containing information about a single PTP Transparent clock Default Datasets for a domain.")
_CPtpClockTransDefaultDSDomainIndex_Type = ClockDomainType
_CPtpClockTransDefaultDSDomainIndex_Object = MibTableColumn
cPtpClockTransDefaultDSDomainIndex = _CPtpClockTransDefaultDSDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 6, 1, 1),
    _CPtpClockTransDefaultDSDomainIndex_Type()
)
cPtpClockTransDefaultDSDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")


class _CPtpClockTransDefaultDSInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockTransDefaultDSInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockTransDefaultDSInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockTransDefaultDSInstanceIndex_Object = MibTableColumn
cPtpClockTransDefaultDSInstanceIndex = _CPtpClockTransDefaultDSInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 6, 1, 2),
    _CPtpClockTransDefaultDSInstanceIndex_Type()
)
cPtpClockTransDefaultDSInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")
_CPtpClockTransDefaultDSClockIdentity_Type = ClockIdentity
_CPtpClockTransDefaultDSClockIdentity_Object = MibTableColumn
cPtpClockTransDefaultDSClockIdentity = _CPtpClockTransDefaultDSClockIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 6, 1, 3),
    _CPtpClockTransDefaultDSClockIdentity_Type()
)
cPtpClockTransDefaultDSClockIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSClockIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSClockIdentity.setReference("Section 8.3.2.2.1 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSClockIdentity.setDescription("This object specifies the value of the clockIdentity attribute of the local clock.")
_CPtpClockTransDefaultDSNumOfPorts_Type = Counter32
_CPtpClockTransDefaultDSNumOfPorts_Object = MibTableColumn
cPtpClockTransDefaultDSNumOfPorts = _CPtpClockTransDefaultDSNumOfPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 6, 1, 4),
    _CPtpClockTransDefaultDSNumOfPorts_Type()
)
cPtpClockTransDefaultDSNumOfPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSNumOfPorts.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSNumOfPorts.setReference("Section 8.3.2.2.2 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSNumOfPorts.setDescription("This object specifies the number of PTP ports of the device.")
_CPtpClockTransDefaultDSDelay_Type = ClockMechanismType
_CPtpClockTransDefaultDSDelay_Object = MibTableColumn
cPtpClockTransDefaultDSDelay = _CPtpClockTransDefaultDSDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 6, 1, 5),
    _CPtpClockTransDefaultDSDelay_Type()
)
cPtpClockTransDefaultDSDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSDelay.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSDelay.setReference("Section 8.3.2.3.1 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSDelay.setDescription("This object, if the transparent clock is an end-to-end transparent clock, has the value shall be E2E; If the transparent clock is a peer-to-peer transparent clock, the value shall be P2P.")
_CPtpClockTransDefaultDSPrimaryDomain_Type = Integer32
_CPtpClockTransDefaultDSPrimaryDomain_Object = MibTableColumn
cPtpClockTransDefaultDSPrimaryDomain = _CPtpClockTransDefaultDSPrimaryDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 6, 1, 6),
    _CPtpClockTransDefaultDSPrimaryDomain_Type()
)
cPtpClockTransDefaultDSPrimaryDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSPrimaryDomain.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSPrimaryDomain.setReference("Section 8.3.2.3.2 of [1]")
if mibBuilder.loadTexts:
    cPtpClockTransDefaultDSPrimaryDomain.setDescription("This object specifies the value of the primary syntonization domain. The initialization value shall be 0.")
_CPtpClockPortTable_Object = MibTable
cPtpClockPortTable = _CPtpClockPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7)
)
if mibBuilder.loadTexts:
    cPtpClockPortTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTable.setDescription("Table of information about the clock ports for a particular domain.")
_CPtpClockPortEntry_Object = MibTableRow
cPtpClockPortEntry = _CPtpClockPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1)
)
cPtpClockPortEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockPortDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortClockInstanceIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortTablePortNumberIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortEntry.setDescription("An entry in the table, containing information about a single clock port.")
_CPtpClockPortDomainIndex_Type = ClockDomainType
_CPtpClockPortDomainIndex_Object = MibTableColumn
cPtpClockPortDomainIndex = _CPtpClockPortDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 1),
    _CPtpClockPortDomainIndex_Type()
)
cPtpClockPortDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockPortClockTypeIndex_Type = ClockType
_CPtpClockPortClockTypeIndex_Object = MibTableColumn
cPtpClockPortClockTypeIndex = _CPtpClockPortClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 2),
    _CPtpClockPortClockTypeIndex_Type()
)
cPtpClockPortClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")


class _CPtpClockPortClockInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockPortClockInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockPortClockInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockPortClockInstanceIndex_Object = MibTableColumn
cPtpClockPortClockInstanceIndex = _CPtpClockPortClockInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 3),
    _CPtpClockPortClockInstanceIndex_Type()
)
cPtpClockPortClockInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortClockInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortClockInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")


class _CPtpClockPortTablePortNumberIndex_Type(ClockPortNumber):
    """Custom type cPtpClockPortTablePortNumberIndex based on ClockPortNumber"""
    subtypeSpec = ClockPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CPtpClockPortTablePortNumberIndex_Type.__name__ = "ClockPortNumber"
_CPtpClockPortTablePortNumberIndex_Object = MibTableColumn
cPtpClockPortTablePortNumberIndex = _CPtpClockPortTablePortNumberIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 4),
    _CPtpClockPortTablePortNumberIndex_Type()
)
cPtpClockPortTablePortNumberIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortTablePortNumberIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTablePortNumberIndex.setDescription("This object specifies the PTP Portnumber for this port.")


class _CPtpClockPortName_Type(DisplayString):
    """Custom type cPtpClockPortName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CPtpClockPortName_Type.__name__ = "DisplayString"
_CPtpClockPortName_Object = MibTableColumn
cPtpClockPortName = _CPtpClockPortName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 5),
    _CPtpClockPortName_Type()
)
cPtpClockPortName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortName.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortName.setDescription("This object specifies the PTP clock port name configured on the router.")
_CPtpClockPortRole_Type = ClockRoleType
_CPtpClockPortRole_Object = MibTableColumn
cPtpClockPortRole = _CPtpClockPortRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 6),
    _CPtpClockPortRole_Type()
)
cPtpClockPortRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRole.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRole.setDescription("This object describes the current role (slave/master) of the port.")
_CPtpClockPortSyncOneStep_Type = TruthValue
_CPtpClockPortSyncOneStep_Object = MibTableColumn
cPtpClockPortSyncOneStep = _CPtpClockPortSyncOneStep_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 7),
    _CPtpClockPortSyncOneStep_Type()
)
cPtpClockPortSyncOneStep.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortSyncOneStep.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortSyncOneStep.setDescription("This object specifies that one-step clock operation between the PTP master and slave device is enabled.")
_CPtpClockPortCurrentPeerAddressType_Type = InetAddressType
_CPtpClockPortCurrentPeerAddressType_Object = MibTableColumn
cPtpClockPortCurrentPeerAddressType = _CPtpClockPortCurrentPeerAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 8),
    _CPtpClockPortCurrentPeerAddressType_Type()
)
cPtpClockPortCurrentPeerAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentPeerAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentPeerAddressType.setDescription("This object specifies the current peer's network address used for PTP communication. Based on the scenario and the setup involved, the values might look like these - Scenario Value ------------------- ---------------- Single Master master port Multiple Masters selected master port Single Slave slave port Multiple Slaves <empty> (In relevant setups, information on available slaves and available masters will be available through cPtpClockPortAssociateTable)")
_CPtpClockPortCurrentPeerAddress_Type = InetAddress
_CPtpClockPortCurrentPeerAddress_Object = MibTableColumn
cPtpClockPortCurrentPeerAddress = _CPtpClockPortCurrentPeerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 9),
    _CPtpClockPortCurrentPeerAddress_Type()
)
cPtpClockPortCurrentPeerAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentPeerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentPeerAddress.setDescription("This object specifies the current peer's network address used for PTP communication. Based on the scenario and the setup involved, the values might look like these - Scenario Value ------------------- ---------------- Single Master master port Multiple Masters selected master port Single Slave slave port Multiple Slaves <empty> (In relevant setups, information on available slaves and available masters will be available through cPtpClockPortAssociateTable)")
_CPtpClockPortNumOfAssociatedPorts_Type = Gauge32
_CPtpClockPortNumOfAssociatedPorts_Object = MibTableColumn
cPtpClockPortNumOfAssociatedPorts = _CPtpClockPortNumOfAssociatedPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 10),
    _CPtpClockPortNumOfAssociatedPorts_Type()
)
cPtpClockPortNumOfAssociatedPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortNumOfAssociatedPorts.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortNumOfAssociatedPorts.setDescription("This object specifies - For a master port - the number of PTP slave sessions (peers) associated with this PTP port. For a slave port - the number of masters available to this slave port (might or might not be peered).")
_CPtpClockPortBlockGMC_Type = TruthValue
_CPtpClockPortBlockGMC_Object = MibTableColumn
cPtpClockPortBlockGMC = _CPtpClockPortBlockGMC_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 11),
    _CPtpClockPortBlockGMC_Type()
)
cPtpClockPortBlockGMC.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortBlockGMC.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortBlockGMC.setDescription("This object specifies that the ptp port is configured with ptp gmc-block or not.")
_CPtpClockRogueMasterDetect_Type = TruthValue
_CPtpClockRogueMasterDetect_Object = MibTableColumn
cPtpClockRogueMasterDetect = _CPtpClockRogueMasterDetect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 7, 1, 12),
    _CPtpClockRogueMasterDetect_Type()
)
cPtpClockRogueMasterDetect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockRogueMasterDetect.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockRogueMasterDetect.setDescription("This object specifies that port receives the PTP packets from other network, which the device is not interested to sync with.")
_CPtpClockPortDSTable_Object = MibTable
cPtpClockPortDSTable = _CPtpClockPortDSTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8)
)
if mibBuilder.loadTexts:
    cPtpClockPortDSTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSTable.setDescription("Table of information about the clock ports dataset for a particular domain.")
_CPtpClockPortDSEntry_Object = MibTableRow
cPtpClockPortDSEntry = _CPtpClockPortDSEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1)
)
cPtpClockPortDSEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockPortDSDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortDSClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortDSClockInstanceIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortDSPortNumberIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockPortDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSEntry.setDescription("An entry in the table, containing port dataset information for a single clock port.")
_CPtpClockPortDSDomainIndex_Type = ClockDomainType
_CPtpClockPortDSDomainIndex_Object = MibTableColumn
cPtpClockPortDSDomainIndex = _CPtpClockPortDSDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 1),
    _CPtpClockPortDSDomainIndex_Type()
)
cPtpClockPortDSDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortDSDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockPortDSClockTypeIndex_Type = ClockType
_CPtpClockPortDSClockTypeIndex_Object = MibTableColumn
cPtpClockPortDSClockTypeIndex = _CPtpClockPortDSClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 2),
    _CPtpClockPortDSClockTypeIndex_Type()
)
cPtpClockPortDSClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortDSClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")


class _CPtpClockPortDSClockInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockPortDSClockInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockPortDSClockInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockPortDSClockInstanceIndex_Object = MibTableColumn
cPtpClockPortDSClockInstanceIndex = _CPtpClockPortDSClockInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 3),
    _CPtpClockPortDSClockInstanceIndex_Type()
)
cPtpClockPortDSClockInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortDSClockInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSClockInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")


class _CPtpClockPortDSPortNumberIndex_Type(ClockPortNumber):
    """Custom type cPtpClockPortDSPortNumberIndex based on ClockPortNumber"""
    subtypeSpec = ClockPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CPtpClockPortDSPortNumberIndex_Type.__name__ = "ClockPortNumber"
_CPtpClockPortDSPortNumberIndex_Object = MibTableColumn
cPtpClockPortDSPortNumberIndex = _CPtpClockPortDSPortNumberIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 4),
    _CPtpClockPortDSPortNumberIndex_Type()
)
cPtpClockPortDSPortNumberIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortDSPortNumberIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSPortNumberIndex.setDescription("This object specifies the PTP portnumber associated with this PTP port.")


class _CPtpClockPortDSName_Type(DisplayString):
    """Custom type cPtpClockPortDSName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CPtpClockPortDSName_Type.__name__ = "DisplayString"
_CPtpClockPortDSName_Object = MibTableColumn
cPtpClockPortDSName = _CPtpClockPortDSName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 5),
    _CPtpClockPortDSName_Type()
)
cPtpClockPortDSName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSName.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSName.setDescription("This object specifies the PTP clock port name.")
_CPtpClockPortDSPortIdentity_Type = OctetString
_CPtpClockPortDSPortIdentity_Object = MibTableColumn
cPtpClockPortDSPortIdentity = _CPtpClockPortDSPortIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 6),
    _CPtpClockPortDSPortIdentity_Type()
)
cPtpClockPortDSPortIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSPortIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSPortIdentity.setDescription("This object specifies the PTP clock port Identity.")
_CPtpClockPortDSAnnouncementInterval_Type = Integer32
_CPtpClockPortDSAnnouncementInterval_Object = MibTableColumn
cPtpClockPortDSAnnouncementInterval = _CPtpClockPortDSAnnouncementInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 7),
    _CPtpClockPortDSAnnouncementInterval_Type()
)
cPtpClockPortDSAnnouncementInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSAnnouncementInterval.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSAnnouncementInterval.setDescription("This object specifies the Announce message transmission interval associated with this clock port.")
_CPtpClockPortDSAnnounceRctTimeout_Type = Integer32
_CPtpClockPortDSAnnounceRctTimeout_Object = MibTableColumn
cPtpClockPortDSAnnounceRctTimeout = _CPtpClockPortDSAnnounceRctTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 8),
    _CPtpClockPortDSAnnounceRctTimeout_Type()
)
cPtpClockPortDSAnnounceRctTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSAnnounceRctTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSAnnounceRctTimeout.setDescription("This object specifies the Announce receipt timeout associated with this clock port.")
_CPtpClockPortDSSyncInterval_Type = Integer32
_CPtpClockPortDSSyncInterval_Object = MibTableColumn
cPtpClockPortDSSyncInterval = _CPtpClockPortDSSyncInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 9),
    _CPtpClockPortDSSyncInterval_Type()
)
cPtpClockPortDSSyncInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSSyncInterval.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSSyncInterval.setDescription("This object specifies the Sync message transmission interval.")
_CPtpClockPortDSMinDelayReqInterval_Type = Integer32
_CPtpClockPortDSMinDelayReqInterval_Object = MibTableColumn
cPtpClockPortDSMinDelayReqInterval = _CPtpClockPortDSMinDelayReqInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 10),
    _CPtpClockPortDSMinDelayReqInterval_Type()
)
cPtpClockPortDSMinDelayReqInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSMinDelayReqInterval.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSMinDelayReqInterval.setDescription("This object specifies the Delay_Req message transmission interval.")
_CPtpClockPortDSPeerDelayReqInterval_Type = Integer32
_CPtpClockPortDSPeerDelayReqInterval_Object = MibTableColumn
cPtpClockPortDSPeerDelayReqInterval = _CPtpClockPortDSPeerDelayReqInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 11),
    _CPtpClockPortDSPeerDelayReqInterval_Type()
)
cPtpClockPortDSPeerDelayReqInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSPeerDelayReqInterval.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSPeerDelayReqInterval.setDescription("This object specifies the Pdelay_Req message transmission interval.")
_CPtpClockPortDSDelayMech_Type = ClockMechanismType
_CPtpClockPortDSDelayMech_Object = MibTableColumn
cPtpClockPortDSDelayMech = _CPtpClockPortDSDelayMech_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 12),
    _CPtpClockPortDSDelayMech_Type()
)
cPtpClockPortDSDelayMech.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSDelayMech.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSDelayMech.setDescription("This object specifies the delay mechanism used. If the clock is an end-to-end clock, the value of the is e2e, else if the clock is a peer to-peer clock, the value shall be p2p.")
_CPtpClockPortDSPeerMeanPathDelay_Type = ClockTimeInterval
_CPtpClockPortDSPeerMeanPathDelay_Object = MibTableColumn
cPtpClockPortDSPeerMeanPathDelay = _CPtpClockPortDSPeerMeanPathDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 13),
    _CPtpClockPortDSPeerMeanPathDelay_Type()
)
cPtpClockPortDSPeerMeanPathDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSPeerMeanPathDelay.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSPeerMeanPathDelay.setDescription("This object specifies the peer meanPathDelay.")
_CPtpClockPortDSGrantDuration_Type = Unsigned32
_CPtpClockPortDSGrantDuration_Object = MibTableColumn
cPtpClockPortDSGrantDuration = _CPtpClockPortDSGrantDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 14),
    _CPtpClockPortDSGrantDuration_Type()
)
cPtpClockPortDSGrantDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSGrantDuration.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSGrantDuration.setDescription("This object specifies the grant duration allocated by the master.")
_CPtpClockPortDSPTPVersion_Type = Integer32
_CPtpClockPortDSPTPVersion_Object = MibTableColumn
cPtpClockPortDSPTPVersion = _CPtpClockPortDSPTPVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 8, 1, 15),
    _CPtpClockPortDSPTPVersion_Type()
)
cPtpClockPortDSPTPVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortDSPTPVersion.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortDSPTPVersion.setDescription("This object specifies the PTP version being used.")
_CPtpClockPortRunningTable_Object = MibTable
cPtpClockPortRunningTable = _CPtpClockPortRunningTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9)
)
if mibBuilder.loadTexts:
    cPtpClockPortRunningTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningTable.setDescription("Table of information about the clock ports running dataset for a particular domain.")
_CPtpClockPortRunningEntry_Object = MibTableRow
cPtpClockPortRunningEntry = _CPtpClockPortRunningEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1)
)
cPtpClockPortRunningEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockPortRunningDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortRunningClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortRunningClockInstanceIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortRunningPortNumberIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockPortRunningEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningEntry.setDescription("An entry in the table, containing runing dataset information about a single clock port.")
_CPtpClockPortRunningDomainIndex_Type = ClockDomainType
_CPtpClockPortRunningDomainIndex_Object = MibTableColumn
cPtpClockPortRunningDomainIndex = _CPtpClockPortRunningDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 1),
    _CPtpClockPortRunningDomainIndex_Type()
)
cPtpClockPortRunningDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortRunningDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockPortRunningClockTypeIndex_Type = ClockType
_CPtpClockPortRunningClockTypeIndex_Object = MibTableColumn
cPtpClockPortRunningClockTypeIndex = _CPtpClockPortRunningClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 2),
    _CPtpClockPortRunningClockTypeIndex_Type()
)
cPtpClockPortRunningClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortRunningClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningClockTypeIndex.setDescription("This object specifies the clock type as defined in the Textual convention description.")


class _CPtpClockPortRunningClockInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockPortRunningClockInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockPortRunningClockInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockPortRunningClockInstanceIndex_Object = MibTableColumn
cPtpClockPortRunningClockInstanceIndex = _CPtpClockPortRunningClockInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 3),
    _CPtpClockPortRunningClockInstanceIndex_Type()
)
cPtpClockPortRunningClockInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortRunningClockInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningClockInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")


class _CPtpClockPortRunningPortNumberIndex_Type(ClockPortNumber):
    """Custom type cPtpClockPortRunningPortNumberIndex based on ClockPortNumber"""
    subtypeSpec = ClockPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CPtpClockPortRunningPortNumberIndex_Type.__name__ = "ClockPortNumber"
_CPtpClockPortRunningPortNumberIndex_Object = MibTableColumn
cPtpClockPortRunningPortNumberIndex = _CPtpClockPortRunningPortNumberIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 4),
    _CPtpClockPortRunningPortNumberIndex_Type()
)
cPtpClockPortRunningPortNumberIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortRunningPortNumberIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningPortNumberIndex.setDescription("This object specifies the PTP portnumber associated with this clock port.")


class _CPtpClockPortRunningName_Type(DisplayString):
    """Custom type cPtpClockPortRunningName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CPtpClockPortRunningName_Type.__name__ = "DisplayString"
_CPtpClockPortRunningName_Object = MibTableColumn
cPtpClockPortRunningName = _CPtpClockPortRunningName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 5),
    _CPtpClockPortRunningName_Type()
)
cPtpClockPortRunningName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningName.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningName.setDescription("This object specifies the PTP clock port name.")
_CPtpClockPortRunningState_Type = ClockPortState
_CPtpClockPortRunningState_Object = MibTableColumn
cPtpClockPortRunningState = _CPtpClockPortRunningState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 6),
    _CPtpClockPortRunningState_Type()
)
cPtpClockPortRunningState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningState.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningState.setDescription("This object specifies the port state returned by PTP engine. initializing - In this state a port initializes its data sets, hardware, and communication facilities. faulty - The fault state of the protocol. disabled - The port shall not place any messages on its communication path. listening - The port is waiting for the announceReceiptTimeout to expire or to receive an Announce message from a master. preMaster - The port shall behave in all respects as though it were in the MASTER state except that it shall not place any messages on its communication path except for Pdelay_Req, Pdelay_Resp, Pdelay_Resp_Follow_Up, signaling, or management messages. master - The port is behaving as a master port. passive - The port shall not place any messages on its communication path except for Pdelay_Req, Pdelay_Resp, Pdelay_Resp_Follow_Up, or signaling messages, or management messages that are a required response to another management message uncalibrated - The local port is preparing to synchronize to the master port. slave - The port is synchronizing to the selected master port.")
_CPtpClockPortRunningRole_Type = ClockRoleType
_CPtpClockPortRunningRole_Object = MibTableColumn
cPtpClockPortRunningRole = _CPtpClockPortRunningRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 7),
    _CPtpClockPortRunningRole_Type()
)
cPtpClockPortRunningRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningRole.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningRole.setDescription("This object specifies the Clock Role.")
_CPtpClockPortRunningInterfaceIndex_Type = InterfaceIndexOrZero
_CPtpClockPortRunningInterfaceIndex_Object = MibTableColumn
cPtpClockPortRunningInterfaceIndex = _CPtpClockPortRunningInterfaceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 8),
    _CPtpClockPortRunningInterfaceIndex_Type()
)
cPtpClockPortRunningInterfaceIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningInterfaceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningInterfaceIndex.setDescription("This object specifies the interface on the router being used by the PTP Clock for PTP communication.")
_CPtpClockPortRunningIPversion_Type = Integer32
_CPtpClockPortRunningIPversion_Object = MibTableColumn
cPtpClockPortRunningIPversion = _CPtpClockPortRunningIPversion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 9),
    _CPtpClockPortRunningIPversion_Type()
)
cPtpClockPortRunningIPversion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningIPversion.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningIPversion.setDescription("This object specifirst the IP version being used for PTP communication (the mapping used).")
_CPtpClockPortRunningEncapsulationType_Type = Integer32
_CPtpClockPortRunningEncapsulationType_Object = MibTableColumn
cPtpClockPortRunningEncapsulationType = _CPtpClockPortRunningEncapsulationType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 10),
    _CPtpClockPortRunningEncapsulationType_Type()
)
cPtpClockPortRunningEncapsulationType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningEncapsulationType.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningEncapsulationType.setDescription("This object specifies the type of encapsulation if the interface is adding extra layers (eg. VLAN, Pseudowire encapsulation...) for the PTP messages.")
_CPtpClockPortRunningTxMode_Type = ClockTxModeType
_CPtpClockPortRunningTxMode_Object = MibTableColumn
cPtpClockPortRunningTxMode = _CPtpClockPortRunningTxMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 11),
    _CPtpClockPortRunningTxMode_Type()
)
cPtpClockPortRunningTxMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningTxMode.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningTxMode.setDescription("This object specifies the clock transmission mode as unicast: Using unicast commnuication channel. multicast: Using Multicast communication channel. multicast-mix: Using multicast-unicast communication channel")
_CPtpClockPortRunningRxMode_Type = ClockTxModeType
_CPtpClockPortRunningRxMode_Object = MibTableColumn
cPtpClockPortRunningRxMode = _CPtpClockPortRunningRxMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 12),
    _CPtpClockPortRunningRxMode_Type()
)
cPtpClockPortRunningRxMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningRxMode.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningRxMode.setDescription("This object specifie the clock receive mode as unicast: Using unicast commnuication channel. multicast: Using Multicast communication channel. multicast-mix: Using multicast-unicast communication channel")
_CPtpClockPortRunningPacketsReceived_Type = Counter64
_CPtpClockPortRunningPacketsReceived_Object = MibTableColumn
cPtpClockPortRunningPacketsReceived = _CPtpClockPortRunningPacketsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 13),
    _CPtpClockPortRunningPacketsReceived_Type()
)
cPtpClockPortRunningPacketsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningPacketsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningPacketsReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cPtpClockPortRunningPacketsReceived.setDescription("This object specifies the packets received on the clock port (cummulative).")
_CPtpClockPortRunningPacketsSent_Type = Counter64
_CPtpClockPortRunningPacketsSent_Object = MibTableColumn
cPtpClockPortRunningPacketsSent = _CPtpClockPortRunningPacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 9, 1, 14),
    _CPtpClockPortRunningPacketsSent_Type()
)
cPtpClockPortRunningPacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortRunningPacketsSent.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortRunningPacketsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cPtpClockPortRunningPacketsSent.setDescription("This object specifies the packets sent on the clock port (cummulative).")
_CPtpClockPortTransDSTable_Object = MibTable
cPtpClockPortTransDSTable = _CPtpClockPortTransDSTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 10)
)
if mibBuilder.loadTexts:
    cPtpClockPortTransDSTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSTable.setDescription("Table of information about the Transparent clock ports running dataset for a particular domain.")
_CPtpClockPortTransDSEntry_Object = MibTableRow
cPtpClockPortTransDSEntry = _CPtpClockPortTransDSEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 10, 1)
)
cPtpClockPortTransDSEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockPortTransDSDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortTransDSInstanceIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortTransDSPortNumberIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockPortTransDSEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSEntry.setDescription("An entry in the table, containing clock port Transparent dataset information about a single clock port")
_CPtpClockPortTransDSDomainIndex_Type = ClockDomainType
_CPtpClockPortTransDSDomainIndex_Object = MibTableColumn
cPtpClockPortTransDSDomainIndex = _CPtpClockPortTransDSDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 10, 1, 1),
    _CPtpClockPortTransDSDomainIndex_Type()
)
cPtpClockPortTransDSDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")


class _CPtpClockPortTransDSInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockPortTransDSInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockPortTransDSInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockPortTransDSInstanceIndex_Object = MibTableColumn
cPtpClockPortTransDSInstanceIndex = _CPtpClockPortTransDSInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 10, 1, 2),
    _CPtpClockPortTransDSInstanceIndex_Type()
)
cPtpClockPortTransDSInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")


class _CPtpClockPortTransDSPortNumberIndex_Type(ClockPortNumber):
    """Custom type cPtpClockPortTransDSPortNumberIndex based on ClockPortNumber"""
    subtypeSpec = ClockPortNumber.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CPtpClockPortTransDSPortNumberIndex_Type.__name__ = "ClockPortNumber"
_CPtpClockPortTransDSPortNumberIndex_Object = MibTableColumn
cPtpClockPortTransDSPortNumberIndex = _CPtpClockPortTransDSPortNumberIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 10, 1, 3),
    _CPtpClockPortTransDSPortNumberIndex_Type()
)
cPtpClockPortTransDSPortNumberIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSPortNumberIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSPortNumberIndex.setReference("Section 7.5.2 Port Identity of [1]")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSPortNumberIndex.setDescription("This object specifies the PTP port number associated with this port.")
_CPtpClockPortTransDSPortIdentity_Type = ClockIdentity
_CPtpClockPortTransDSPortIdentity_Object = MibTableColumn
cPtpClockPortTransDSPortIdentity = _CPtpClockPortTransDSPortIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 10, 1, 4),
    _CPtpClockPortTransDSPortIdentity_Type()
)
cPtpClockPortTransDSPortIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSPortIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSPortIdentity.setReference("Section 8.3.3.2.1 of [1]")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSPortIdentity.setDescription("This object specifies the value of the PortIdentity attribute of the local port.")
_CPtpClockPortTransDSlogMinPdelayReqInt_Type = Integer32
_CPtpClockPortTransDSlogMinPdelayReqInt_Object = MibTableColumn
cPtpClockPortTransDSlogMinPdelayReqInt = _CPtpClockPortTransDSlogMinPdelayReqInt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 10, 1, 5),
    _CPtpClockPortTransDSlogMinPdelayReqInt_Type()
)
cPtpClockPortTransDSlogMinPdelayReqInt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSlogMinPdelayReqInt.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSlogMinPdelayReqInt.setReference("Section 8.3.3.3.1 of [1]")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSlogMinPdelayReqInt.setDescription("This object specifies the value of the logarithm to the base 2 of the minPdelayReqInterval.")
_CPtpClockPortTransDSFaultyFlag_Type = TruthValue
_CPtpClockPortTransDSFaultyFlag_Object = MibTableColumn
cPtpClockPortTransDSFaultyFlag = _CPtpClockPortTransDSFaultyFlag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 10, 1, 6),
    _CPtpClockPortTransDSFaultyFlag_Type()
)
cPtpClockPortTransDSFaultyFlag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSFaultyFlag.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSFaultyFlag.setReference("Section 8.3.3.3.2 of [1]")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSFaultyFlag.setDescription("This object specifies the value TRUE if the port is faulty and FALSE if the port is operating normally.")
_CPtpClockPortTransDSPeerMeanPathDelay_Type = ClockTimeInterval
_CPtpClockPortTransDSPeerMeanPathDelay_Object = MibTableColumn
cPtpClockPortTransDSPeerMeanPathDelay = _CPtpClockPortTransDSPeerMeanPathDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 10, 1, 7),
    _CPtpClockPortTransDSPeerMeanPathDelay_Type()
)
cPtpClockPortTransDSPeerMeanPathDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSPeerMeanPathDelay.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSPeerMeanPathDelay.setReference("Section 8.3.3.3.3 of [1]")
if mibBuilder.loadTexts:
    cPtpClockPortTransDSPeerMeanPathDelay.setDescription("This object specifies, (if the delayMechanism used is P2P) the value is the estimate of the current one-way propagation delay, i.e., <meanPathDelay> on the link attached to this port computed using the peer delay mechanism. If the value of the delayMechanism used is E2E, then the value will be zero.")
_CPtpClockPortAssociateTable_Object = MibTable
cPtpClockPortAssociateTable = _CPtpClockPortAssociateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11)
)
if mibBuilder.loadTexts:
    cPtpClockPortAssociateTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateTable.setDescription("Table of information about a given port's associated ports. For a master port - multiple slave ports which have established sessions with the current master port. For a slave port - the list of masters available for a given slave port. Session information (pkts, errors) to be displayed based on availability and scenario.")
_CPtpClockPortAssociateEntry_Object = MibTableRow
cPtpClockPortAssociateEntry = _CPtpClockPortAssociateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1)
)
cPtpClockPortAssociateEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockPortCurrentDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortCurrentClockTypeIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortCurrentClockInstanceIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortCurrentPortNumberIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockPortAssociatePortIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockPortAssociateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateEntry.setDescription("An entry in the table, containing information about a single associated port for the given clockport.")
_CPtpClockPortCurrentDomainIndex_Type = ClockDomainType
_CPtpClockPortCurrentDomainIndex_Object = MibTableColumn
cPtpClockPortCurrentDomainIndex = _CPtpClockPortCurrentDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 1),
    _CPtpClockPortCurrentDomainIndex_Type()
)
cPtpClockPortCurrentDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentDomainIndex.setDescription("This object specifies the given port's domain number.")
_CPtpClockPortCurrentClockTypeIndex_Type = ClockType
_CPtpClockPortCurrentClockTypeIndex_Object = MibTableColumn
cPtpClockPortCurrentClockTypeIndex = _CPtpClockPortCurrentClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 2),
    _CPtpClockPortCurrentClockTypeIndex_Type()
)
cPtpClockPortCurrentClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentClockTypeIndex.setDescription("This object specifies the given port's clock type.")
_CPtpClockPortCurrentClockInstanceIndex_Type = ClockInstanceType
_CPtpClockPortCurrentClockInstanceIndex_Object = MibTableColumn
cPtpClockPortCurrentClockInstanceIndex = _CPtpClockPortCurrentClockInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 3),
    _CPtpClockPortCurrentClockInstanceIndex_Type()
)
cPtpClockPortCurrentClockInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentClockInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentClockInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")
_CPtpClockPortCurrentPortNumberIndex_Type = ClockPortNumber
_CPtpClockPortCurrentPortNumberIndex_Object = MibTableColumn
cPtpClockPortCurrentPortNumberIndex = _CPtpClockPortCurrentPortNumberIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 4),
    _CPtpClockPortCurrentPortNumberIndex_Type()
)
cPtpClockPortCurrentPortNumberIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentPortNumberIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortCurrentPortNumberIndex.setDescription("This object specifies the PTP Port Number for the given port.")


class _CPtpClockPortAssociatePortIndex_Type(Unsigned32):
    """Custom type cPtpClockPortAssociatePortIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CPtpClockPortAssociatePortIndex_Type.__name__ = "Unsigned32"
_CPtpClockPortAssociatePortIndex_Object = MibTableColumn
cPtpClockPortAssociatePortIndex = _CPtpClockPortAssociatePortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 5),
    _CPtpClockPortAssociatePortIndex_Type()
)
cPtpClockPortAssociatePortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockPortAssociatePortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortAssociatePortIndex.setDescription("This object specifies the associated port's serial number in the current port's context.")
_CPtpClockPortAssociateAddressType_Type = InetAddressType
_CPtpClockPortAssociateAddressType_Object = MibTableColumn
cPtpClockPortAssociateAddressType = _CPtpClockPortAssociateAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 6),
    _CPtpClockPortAssociateAddressType_Type()
)
cPtpClockPortAssociateAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateAddressType.setDescription("This object specifies the peer port's network address type used for PTP communication.")
_CPtpClockPortAssociateAddress_Type = InetAddress
_CPtpClockPortAssociateAddress_Object = MibTableColumn
cPtpClockPortAssociateAddress = _CPtpClockPortAssociateAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 7),
    _CPtpClockPortAssociateAddress_Type()
)
cPtpClockPortAssociateAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateAddress.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateAddress.setDescription("This object specifies the peer port's network address used for PTP communication.")
_CPtpClockPortAssociatePacketsSent_Type = Counter64
_CPtpClockPortAssociatePacketsSent_Object = MibTableColumn
cPtpClockPortAssociatePacketsSent = _CPtpClockPortAssociatePacketsSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 8),
    _CPtpClockPortAssociatePacketsSent_Type()
)
cPtpClockPortAssociatePacketsSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortAssociatePacketsSent.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortAssociatePacketsSent.setUnits("packets")
if mibBuilder.loadTexts:
    cPtpClockPortAssociatePacketsSent.setDescription("The number of packets sent to this peer port from the current port.")
_CPtpClockPortAssociatePacketsReceived_Type = Counter64
_CPtpClockPortAssociatePacketsReceived_Object = MibTableColumn
cPtpClockPortAssociatePacketsReceived = _CPtpClockPortAssociatePacketsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 9),
    _CPtpClockPortAssociatePacketsReceived_Type()
)
cPtpClockPortAssociatePacketsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortAssociatePacketsReceived.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortAssociatePacketsReceived.setUnits("packets")
if mibBuilder.loadTexts:
    cPtpClockPortAssociatePacketsReceived.setDescription("The number of packets received from this peer port by the current port.")
_CPtpClockPortAssociateInErrors_Type = Counter64
_CPtpClockPortAssociateInErrors_Object = MibTableColumn
cPtpClockPortAssociateInErrors = _CPtpClockPortAssociateInErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 10),
    _CPtpClockPortAssociateInErrors_Type()
)
cPtpClockPortAssociateInErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateInErrors.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateInErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateInErrors.setDescription("This object specifies the input errors associated with the peer port.")
_CPtpClockPortAssociateOutErrors_Type = Counter64
_CPtpClockPortAssociateOutErrors_Object = MibTableColumn
cPtpClockPortAssociateOutErrors = _CPtpClockPortAssociateOutErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 11, 1, 11),
    _CPtpClockPortAssociateOutErrors_Type()
)
cPtpClockPortAssociateOutErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateOutErrors.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateOutErrors.setUnits("packets")
if mibBuilder.loadTexts:
    cPtpClockPortAssociateOutErrors.setDescription("This object specifies the output errors associated with the peer port.")
_CPtpClockSystemTimePropertiesTable_Object = MibTable
cPtpClockSystemTimePropertiesTable = _CPtpClockSystemTimePropertiesTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 12)
)
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesTable.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesTable.setDescription("Table of information about the PTP clock System Timeproperties.")
_CPtpClockSystemTimePropertiesEntry_Object = MibTableRow
cPtpClockSystemTimePropertiesEntry = _CPtpClockSystemTimePropertiesEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 12, 1)
)
cPtpClockSystemTimePropertiesEntry.setIndexNames(
    (0, "CISCO-PTP-MIB", "cPtpClockSystemTimePropertiesDomainIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockSystemTimePropertiesInstanceIndex"),
    (0, "CISCO-PTP-MIB", "cPtpClockSystemTimePropertiesClockTypeIndex"),
)
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesEntry.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesEntry.setDescription("An entry in the table, containing information about a single PTP clock timeproperties for a domain.")
_CPtpClockSystemTimePropertiesDomainIndex_Type = ClockDomainType
_CPtpClockSystemTimePropertiesDomainIndex_Object = MibTableColumn
cPtpClockSystemTimePropertiesDomainIndex = _CPtpClockSystemTimePropertiesDomainIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 12, 1, 1),
    _CPtpClockSystemTimePropertiesDomainIndex_Type()
)
cPtpClockSystemTimePropertiesDomainIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesDomainIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesDomainIndex.setDescription("This object specifies the domain number used to create logical group of PTP devices.")
_CPtpClockSystemTimePropertiesClockTypeIndex_Type = ClockType
_CPtpClockSystemTimePropertiesClockTypeIndex_Object = MibTableColumn
cPtpClockSystemTimePropertiesClockTypeIndex = _CPtpClockSystemTimePropertiesClockTypeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 12, 1, 2),
    _CPtpClockSystemTimePropertiesClockTypeIndex_Type()
)
cPtpClockSystemTimePropertiesClockTypeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesClockTypeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesClockTypeIndex.setDescription("This object specifies the clock type as defined in the textual convention description.")


class _CPtpClockSystemTimePropertiesInstanceIndex_Type(ClockInstanceType):
    """Custom type cPtpClockSystemTimePropertiesInstanceIndex based on ClockInstanceType"""
    subtypeSpec = ClockInstanceType.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CPtpClockSystemTimePropertiesInstanceIndex_Type.__name__ = "ClockInstanceType"
_CPtpClockSystemTimePropertiesInstanceIndex_Object = MibTableColumn
cPtpClockSystemTimePropertiesInstanceIndex = _CPtpClockSystemTimePropertiesInstanceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 12, 1, 3),
    _CPtpClockSystemTimePropertiesInstanceIndex_Type()
)
cPtpClockSystemTimePropertiesInstanceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesInstanceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesInstanceIndex.setDescription("This object specifies the instance of the clock for this clock type in the given domain.")
_CPtpClockSystemTimePropertiesClockSyntonized_Type = TruthValue
_CPtpClockSystemTimePropertiesClockSyntonized_Object = MibTableColumn
cPtpClockSystemTimePropertiesClockSyntonized = _CPtpClockSystemTimePropertiesClockSyntonized_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 12, 1, 4),
    _CPtpClockSystemTimePropertiesClockSyntonized_Type()
)
cPtpClockSystemTimePropertiesClockSyntonized.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesClockSyntonized.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesClockSyntonized.setDescription("This object specifies if slave device's ptp clock is in sync with GM clock or not.")
_CPtpClockSystemTimePropertiesDomainSyntonized_Type = TruthValue
_CPtpClockSystemTimePropertiesDomainSyntonized_Object = MibTableColumn
cPtpClockSystemTimePropertiesDomainSyntonized = _CPtpClockSystemTimePropertiesDomainSyntonized_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 12, 1, 5),
    _CPtpClockSystemTimePropertiesDomainSyntonized_Type()
)
cPtpClockSystemTimePropertiesDomainSyntonized.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesDomainSyntonized.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesDomainSyntonized.setDescription("This object specifies if slave device's ptp clock domain value is in sync with GM clock or not.")
_CPtpClockSystemTimePropertiesFrequencyOffset_Type = Integer32
_CPtpClockSystemTimePropertiesFrequencyOffset_Object = MibTableColumn
cPtpClockSystemTimePropertiesFrequencyOffset = _CPtpClockSystemTimePropertiesFrequencyOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 1, 2, 12, 1, 6),
    _CPtpClockSystemTimePropertiesFrequencyOffset_Type()
)
cPtpClockSystemTimePropertiesFrequencyOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesFrequencyOffset.setStatus("current")
if mibBuilder.loadTexts:
    cPtpClockSystemTimePropertiesFrequencyOffset.setDescription("This object specifies the timeproperties value of frequency offset.")
_CiscoPtpMIBConformance_ObjectIdentity = ObjectIdentity
ciscoPtpMIBConformance = _CiscoPtpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2)
)
_CiscoPtpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPtpMIBCompliances = _CiscoPtpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 1)
)
_CiscoPtpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPtpMIBGroups = _CiscoPtpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2)
)

# Managed Objects groups

ciscoPtpMIBSystemInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 1)
)
ciscoPtpMIBSystemInfoGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpSystemDomainTotals"),
        ("CISCO-PTP-MIB", "cPtpDomainClockPortsTotal"),
        ("CISCO-PTP-MIB", "cPtpDomainClockPortPhysicalInterfacesTotal"),
        ("CISCO-PTP-MIB", "cPtpClockInput1ppsEnabled"),
        ("CISCO-PTP-MIB", "cPtpClockOutput1ppsEnabled"),
        ("CISCO-PTP-MIB", "cPtpClockOutput1ppsOffsetEnabled"),
        ("CISCO-PTP-MIB", "cPtpClockInputFrequencyEnabled"),
        ("CISCO-PTP-MIB", "cPtpClockTODEnabled"),
        ("CISCO-PTP-MIB", "cPtpClockOutput1ppsOffsetValue"),
        ("CISCO-PTP-MIB", "cPtpClockOutput1ppsOffsetNegative"),
        ("CISCO-PTP-MIB", "cPtpSystemProfile"),
        ("CISCO-PTP-MIB", "cPtpClockInput1ppsInterface"),
        ("CISCO-PTP-MIB", "cPtpClockOutput1ppsInterface"),
        ("CISCO-PTP-MIB", "cPtpClockTODInterface"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBSystemInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBSystemInfoGroup.setDescription("Group which aggregates objects describing system-wide information")

ciscoPtpMIBClockCurrentDSGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 2)
)
ciscoPtpMIBClockCurrentDSGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockCurrentDSStepsRemoved"),
        ("CISCO-PTP-MIB", "cPtpClockCurrentDSOffsetFromMaster"),
        ("CISCO-PTP-MIB", "cPtpClockCurrentDSMeanPathDelay"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockCurrentDSGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockCurrentDSGroup.setDescription("Group which aggregates objects describing PTP Current Dataset information")

ciscoPtpMIBClockParentDSGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 3)
)
ciscoPtpMIBClockParentDSGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockParentDSParentPortIdentity"),
        ("CISCO-PTP-MIB", "cPtpClockParentDSParentStats"),
        ("CISCO-PTP-MIB", "cPtpClockParentDSOffset"),
        ("CISCO-PTP-MIB", "cPtpClockParentDSClockPhChRate"),
        ("CISCO-PTP-MIB", "cPtpClockParentDSGMClockIdentity"),
        ("CISCO-PTP-MIB", "cPtpClockParentDSGMClockPriority1"),
        ("CISCO-PTP-MIB", "cPtpClockParentDSGMClockPriority2"),
        ("CISCO-PTP-MIB", "cPtpClockParentDSGMClockQualityClass"),
        ("CISCO-PTP-MIB", "cPtpClockParentDSGMClockQualityAccuracy"),
        ("CISCO-PTP-MIB", "cPtpClockParentDSGMClockQualityOffset"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockParentDSGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockParentDSGroup.setDescription("Group which aggregates objects describing PTP Parent Dataset information")

ciscoPtpMIBClockDefaultDSGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 4)
)
ciscoPtpMIBClockDefaultDSGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockDefaultDSTwoStepFlag"),
        ("CISCO-PTP-MIB", "cPtpClockDefaultDSClockIdentity"),
        ("CISCO-PTP-MIB", "cPtpClockDefaultDSPriority1"),
        ("CISCO-PTP-MIB", "cPtpClockDefaultDSPriority2"),
        ("CISCO-PTP-MIB", "cPtpClockDefaultDSSlaveOnly"),
        ("CISCO-PTP-MIB", "cPtpClockDefaultDSQualityClass"),
        ("CISCO-PTP-MIB", "cPtpClockDefaultDSQualityAccuracy"),
        ("CISCO-PTP-MIB", "cPtpClockDefaultDSQualityOffset"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockDefaultDSGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockDefaultDSGroup.setDescription("Group which aggregates objects describing PTP Default Dataset information")

ciscoPtpMIBClockRunningGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 5)
)
ciscoPtpMIBClockRunningGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockRunningState"),
        ("CISCO-PTP-MIB", "cPtpClockRunningPacketsSent"),
        ("CISCO-PTP-MIB", "cPtpClockRunningPacketsReceived"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockRunningGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockRunningGroup.setDescription("Group which aggregates objects describing PTP running state information")

ciscoPtpMIBClockTimepropertiesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 6)
)
ciscoPtpMIBClockTimepropertiesGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockTimePropertiesDSCurrentUTCOffsetValid"),
        ("CISCO-PTP-MIB", "cPtpClockTimePropertiesDSCurrentUTCOffset"),
        ("CISCO-PTP-MIB", "cPtpClockTimePropertiesDSLeap59"),
        ("CISCO-PTP-MIB", "cPtpClockTimePropertiesDSLeap61"),
        ("CISCO-PTP-MIB", "cPtpClockTimePropertiesDSTimeTraceable"),
        ("CISCO-PTP-MIB", "cPtpClockTimePropertiesDSFreqTraceable"),
        ("CISCO-PTP-MIB", "cPtpClockTimePropertiesDSPTPTimescale"),
        ("CISCO-PTP-MIB", "cPtpClockTimePropertiesDSSource"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockTimepropertiesGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockTimepropertiesGroup.setDescription("Group which aggregates objects describing PTP Time Properties information")

ciscoPtpMIBClockTranparentDSGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 7)
)
ciscoPtpMIBClockTranparentDSGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockTransDefaultDSClockIdentity"),
        ("CISCO-PTP-MIB", "cPtpClockTransDefaultDSNumOfPorts"),
        ("CISCO-PTP-MIB", "cPtpClockTransDefaultDSDelay"),
        ("CISCO-PTP-MIB", "cPtpClockTransDefaultDSPrimaryDomain"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockTranparentDSGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockTranparentDSGroup.setDescription("Group which aggregates objects describing PTP Transparent Dataset information")

ciscoPtpMIBClockPortGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 8)
)
ciscoPtpMIBClockPortGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockPortName"),
        ("CISCO-PTP-MIB", "cPtpClockPortSyncOneStep"),
        ("CISCO-PTP-MIB", "cPtpClockPortCurrentPeerAddress"),
        ("CISCO-PTP-MIB", "cPtpClockPortNumOfAssociatedPorts"),
        ("CISCO-PTP-MIB", "cPtpClockPortCurrentPeerAddressType"),
        ("CISCO-PTP-MIB", "cPtpClockPortRole"),
        ("CISCO-PTP-MIB", "cPtpClockPortBlockGMC"),
        ("CISCO-PTP-MIB", "cPtpClockRogueMasterDetect"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortGroup.setDescription("Group which aggregates objects describing information for a given PTP Port.")

ciscoPtpMIBClockPortDSGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 9)
)
ciscoPtpMIBClockPortDSGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockPortDSName"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSPortIdentity"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSAnnouncementInterval"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSAnnounceRctTimeout"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSSyncInterval"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSMinDelayReqInterval"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSPeerDelayReqInterval"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSDelayMech"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSPeerMeanPathDelay"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSGrantDuration"),
        ("CISCO-PTP-MIB", "cPtpClockPortDSPTPVersion"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortDSGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortDSGroup.setDescription("Group which aggregates objects describing PTP Port Dataset information")

ciscoPtpMIBClockPortRunningGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 10)
)
ciscoPtpMIBClockPortRunningGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockPortRunningName"),
        ("CISCO-PTP-MIB", "cPtpClockPortRunningState"),
        ("CISCO-PTP-MIB", "cPtpClockPortRunningRole"),
        ("CISCO-PTP-MIB", "cPtpClockPortRunningInterfaceIndex"),
        ("CISCO-PTP-MIB", "cPtpClockPortRunningIPversion"),
        ("CISCO-PTP-MIB", "cPtpClockPortRunningEncapsulationType"),
        ("CISCO-PTP-MIB", "cPtpClockPortRunningTxMode"),
        ("CISCO-PTP-MIB", "cPtpClockPortRunningRxMode"),
        ("CISCO-PTP-MIB", "cPtpClockPortRunningPacketsReceived"),
        ("CISCO-PTP-MIB", "cPtpClockPortRunningPacketsSent"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortRunningGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortRunningGroup.setDescription("Group which aggregates objects describing PTP running interface information")

ciscoPtpMIBClockPortTransDSGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 11)
)
ciscoPtpMIBClockPortTransDSGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockPortTransDSPortIdentity"),
        ("CISCO-PTP-MIB", "cPtpClockPortTransDSlogMinPdelayReqInt"),
        ("CISCO-PTP-MIB", "cPtpClockPortTransDSFaultyFlag"),
        ("CISCO-PTP-MIB", "cPtpClockPortTransDSPeerMeanPathDelay"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortTransDSGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortTransDSGroup.setDescription("Group which aggregates objects describing PTP TransparentDS Dataset information")

ciscoPtpMIBClockPortAssociateGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 12)
)
ciscoPtpMIBClockPortAssociateGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockPortAssociatePacketsSent"),
        ("CISCO-PTP-MIB", "cPtpClockPortAssociatePacketsReceived"),
        ("CISCO-PTP-MIB", "cPtpClockPortAssociateAddress"),
        ("CISCO-PTP-MIB", "cPtpClockPortAssociateAddressType"),
        ("CISCO-PTP-MIB", "cPtpClockPortAssociateInErrors"),
        ("CISCO-PTP-MIB", "cPtpClockPortAssociateOutErrors"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortAssociateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockPortAssociateGroup.setDescription("Group which aggregates objects describing information on peer PTP ports for a given PTP clock-port.")

ciscoPtpMIBClockSystemTimePropertiesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 14)
)
ciscoPtpMIBClockSystemTimePropertiesGroup.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockSystemTimePropertiesClockSyntonized"),
        ("CISCO-PTP-MIB", "cPtpClockSystemTimePropertiesDomainSyntonized"),
        ("CISCO-PTP-MIB", "cPtpClockSystemTimePropertiesFrequencyOffset"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBClockSystemTimePropertiesGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPtpMIBClockSystemTimePropertiesGroup.setDescription("Group which aggregates objects describing PTP Time Properties information.")


# Notification objects

ciscoPtpGMClockChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 0, 1)
)
ciscoPtpGMClockChange.setObjects(
    ("CISCO-PTP-MIB", "cPtpClockParentDSGMClockIdentity")
)
if mibBuilder.loadTexts:
    ciscoPtpGMClockChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPtpGMClockChange.setDescription("A ciscoPtpPGMClockChange notification is generated when the value of cPtpClockParentDSGMClockIdentity is changed. The Notification contains the PTP new grand master clock identity.")

ciscoPtpParentClockChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 0, 2)
)
ciscoPtpParentClockChange.setObjects(
    ("CISCO-PTP-MIB", "cPtpClockParentDSParentPortIdentity")
)
if mibBuilder.loadTexts:
    ciscoPtpParentClockChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPtpParentClockChange.setDescription("A ciscoPtpParentlockChange notification is generated when the value of cPtpClockParentPortIdentity is changed. The Notification contains PTP new parent clock identity and the port on which this is learnt.")

ciscoPtpRogueMaster = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 0, 3)
)
ciscoPtpRogueMaster.setObjects(
      *(("CISCO-PTP-MIB", "cPtpClockRogueMasterDetect"),
        ("CISCO-PTP-MIB", "cPtpClockPortName"))
)
if mibBuilder.loadTexts:
    ciscoPtpRogueMaster.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPtpRogueMaster.setDescription("A ciscoPtpRogueMaster notification is generated when the value of cPtpClockRogueMasterDetect is changed. This object specifies the ptp rogue master detection on the port")


# Notifications groups

ciscoPtpMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 2, 13)
)
ciscoPtpMIBNotificationGroup.setObjects(
      *(("CISCO-PTP-MIB", "ciscoPtpParentClockChange"),
        ("CISCO-PTP-MIB", "ciscoPtpGMClockChange"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPtpMIBNotificationGroup.setDescription("Group which aggregates objects describing information of PTP notifications for changes in PTP parent clock and grand master clock.")


# Agent capabilities


# Module compliance

ciscoPtpMIBCompliances1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 1, 1)
)
ciscoPtpMIBCompliances1.setObjects(
    ("CISCO-PTP-MIB", "ciscoPtpMIBSystemInfoGroup")
)
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances1.setDescription("Compliance statement for agents that provide read-only support for CISCO-PTP-MIB. Such devices can only be monitored using this MIB module. The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")

ciscoPtpMIBCompliances2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 1, 2)
)
ciscoPtpMIBCompliances2.setObjects(
      *(("CISCO-PTP-MIB", "ciscoPtpMIBClockCurrentDSGroup"),
        ("CISCO-PTP-MIB", "ciscoPtpMIBClockParentDSGroup"),
        ("CISCO-PTP-MIB", "ciscoPtpMIBClockDefaultDSGroup"),
        ("CISCO-PTP-MIB", "ciscoPtpMIBClockRunningGroup"),
        ("CISCO-PTP-MIB", "ciscoPtpMIBClockTimepropertiesGroup"),
        ("CISCO-PTP-MIB", "ciscoPtpMIBClockSystemTimePropertiesGroup"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances2.setDescription("Compliance statement for agents that provide read-only support for CISCO-PTP-MIB. Such devices can only be monitored using this MIB module. The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")

ciscoPtpMIBCompliances3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 1, 3)
)
ciscoPtpMIBCompliances3.setObjects(
      *(("CISCO-PTP-MIB", "ciscoPtpMIBClockPortGroup"),
        ("CISCO-PTP-MIB", "ciscoPtpMIBClockPortDSGroup"),
        ("CISCO-PTP-MIB", "ciscoPtpMIBClockPortRunningGroup"),
        ("CISCO-PTP-MIB", "ciscoPtpMIBClockPortAssociateGroup"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances3.setDescription("Compliance statement for agents that provide read-only support for CISCO-PTP-MIB. Such devices can only be monitored using this MIB module. The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")

ciscoPtpMIBCompliances4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 1, 4)
)
ciscoPtpMIBCompliances4.setObjects(
      *(("CISCO-PTP-MIB", "ciscoPtpMIBClockTranparentDSGroup"),
        ("CISCO-PTP-MIB", "ciscoPtpMIBClockPortTransDSGroup"))
)
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances4.setDescription("Compliance statement for agents that provide read-only support for CISCO-PTP-MIB. Such devices can only be monitored using this MIB module. The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")

ciscoPtpMIBCompliances5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 760, 2, 1, 5)
)
ciscoPtpMIBCompliances5.setObjects(
    ("CISCO-PTP-MIB", "ciscoPtpMIBNotificationGroup")
)
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPtpMIBCompliances5.setDescription("Compliance statement for agents that provide read-only support for CISCO-PTP-MIB. Such devices can only be monitored using this MIB module. The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PTP-MIB",
    **{"ClockDomainType": ClockDomainType,
       "ClockIdentity": ClockIdentity,
       "ClockIntervalBase2": ClockIntervalBase2,
       "ClockMechanismType": ClockMechanismType,
       "ClockInstanceType": ClockInstanceType,
       "ClockPortNumber": ClockPortNumber,
       "ClockPortState": ClockPortState,
       "ClockProfileType": ClockProfileType,
       "ClockQualityAccuracyType": ClockQualityAccuracyType,
       "ClockQualityClassType": ClockQualityClassType,
       "ClockRoleType": ClockRoleType,
       "ClockStateType": ClockStateType,
       "ClockTimeSourceType": ClockTimeSourceType,
       "ClockTimeInterval": ClockTimeInterval,
       "ClockTxModeType": ClockTxModeType,
       "ClockType": ClockType,
       "ciscoPtpMIB": ciscoPtpMIB,
       "ciscoPtpMIBNotifs": ciscoPtpMIBNotifs,
       "ciscoPtpGMClockChange": ciscoPtpGMClockChange,
       "ciscoPtpParentClockChange": ciscoPtpParentClockChange,
       "ciscoPtpRogueMaster": ciscoPtpRogueMaster,
       "ciscoPtpMIBObjects": ciscoPtpMIBObjects,
       "ciscoPtpMIBSystemInfo": ciscoPtpMIBSystemInfo,
       "cPtpSystemTable": cPtpSystemTable,
       "cPtpSystemEntry": cPtpSystemEntry,
       "cPtpDomainIndex": cPtpDomainIndex,
       "cPtpInstanceIndex": cPtpInstanceIndex,
       "cPtpDomainClockPortsTotal": cPtpDomainClockPortsTotal,
       "cPtpDomainClockPortPhysicalInterfacesTotal": cPtpDomainClockPortPhysicalInterfacesTotal,
       "cPtpSystemDomainTable": cPtpSystemDomainTable,
       "cPtpSystemDomainEntry": cPtpSystemDomainEntry,
       "cPtpSystemDomainClockTypeIndex": cPtpSystemDomainClockTypeIndex,
       "cPtpSystemDomainTotals": cPtpSystemDomainTotals,
       "cPtpClockNodeTable": cPtpClockNodeTable,
       "cPtpClockNodeEntry": cPtpClockNodeEntry,
       "cPtpClockDomainIndex": cPtpClockDomainIndex,
       "cPtpClockTypeIndex": cPtpClockTypeIndex,
       "cPtpClockInstanceIndex": cPtpClockInstanceIndex,
       "cPtpClockInput1ppsEnabled": cPtpClockInput1ppsEnabled,
       "cPtpClockInputFrequencyEnabled": cPtpClockInputFrequencyEnabled,
       "cPtpClockTODEnabled": cPtpClockTODEnabled,
       "cPtpClockOutput1ppsEnabled": cPtpClockOutput1ppsEnabled,
       "cPtpClockOutput1ppsOffsetEnabled": cPtpClockOutput1ppsOffsetEnabled,
       "cPtpClockOutput1ppsOffsetValue": cPtpClockOutput1ppsOffsetValue,
       "cPtpClockOutput1ppsOffsetNegative": cPtpClockOutput1ppsOffsetNegative,
       "cPtpClockInput1ppsInterface": cPtpClockInput1ppsInterface,
       "cPtpClockOutput1ppsInterface": cPtpClockOutput1ppsInterface,
       "cPtpClockTODInterface": cPtpClockTODInterface,
       "cPtpSystemProfile": cPtpSystemProfile,
       "ciscoPtpMIBClockInfo": ciscoPtpMIBClockInfo,
       "cPtpClockCurrentDSTable": cPtpClockCurrentDSTable,
       "cPtpClockCurrentDSEntry": cPtpClockCurrentDSEntry,
       "cPtpClockCurrentDSDomainIndex": cPtpClockCurrentDSDomainIndex,
       "cPtpClockCurrentDSClockTypeIndex": cPtpClockCurrentDSClockTypeIndex,
       "cPtpClockCurrentDSInstanceIndex": cPtpClockCurrentDSInstanceIndex,
       "cPtpClockCurrentDSStepsRemoved": cPtpClockCurrentDSStepsRemoved,
       "cPtpClockCurrentDSOffsetFromMaster": cPtpClockCurrentDSOffsetFromMaster,
       "cPtpClockCurrentDSMeanPathDelay": cPtpClockCurrentDSMeanPathDelay,
       "cPtpClockParentDSTable": cPtpClockParentDSTable,
       "cPtpClockParentDSEntry": cPtpClockParentDSEntry,
       "cPtpClockParentDSDomainIndex": cPtpClockParentDSDomainIndex,
       "cPtpClockParentDSClockTypeIndex": cPtpClockParentDSClockTypeIndex,
       "cPtpClockParentDSInstanceIndex": cPtpClockParentDSInstanceIndex,
       "cPtpClockParentDSParentPortIdentity": cPtpClockParentDSParentPortIdentity,
       "cPtpClockParentDSParentStats": cPtpClockParentDSParentStats,
       "cPtpClockParentDSOffset": cPtpClockParentDSOffset,
       "cPtpClockParentDSClockPhChRate": cPtpClockParentDSClockPhChRate,
       "cPtpClockParentDSGMClockIdentity": cPtpClockParentDSGMClockIdentity,
       "cPtpClockParentDSGMClockPriority1": cPtpClockParentDSGMClockPriority1,
       "cPtpClockParentDSGMClockPriority2": cPtpClockParentDSGMClockPriority2,
       "cPtpClockParentDSGMClockQualityClass": cPtpClockParentDSGMClockQualityClass,
       "cPtpClockParentDSGMClockQualityAccuracy": cPtpClockParentDSGMClockQualityAccuracy,
       "cPtpClockParentDSGMClockQualityOffset": cPtpClockParentDSGMClockQualityOffset,
       "cPtpClockDefaultDSTable": cPtpClockDefaultDSTable,
       "cPtpClockDefaultDSEntry": cPtpClockDefaultDSEntry,
       "cPtpClockDefaultDSDomainIndex": cPtpClockDefaultDSDomainIndex,
       "cPtpClockDefaultDSClockTypeIndex": cPtpClockDefaultDSClockTypeIndex,
       "cPtpClockDefaultDSInstanceIndex": cPtpClockDefaultDSInstanceIndex,
       "cPtpClockDefaultDSTwoStepFlag": cPtpClockDefaultDSTwoStepFlag,
       "cPtpClockDefaultDSClockIdentity": cPtpClockDefaultDSClockIdentity,
       "cPtpClockDefaultDSPriority1": cPtpClockDefaultDSPriority1,
       "cPtpClockDefaultDSPriority2": cPtpClockDefaultDSPriority2,
       "cPtpClockDefaultDSSlaveOnly": cPtpClockDefaultDSSlaveOnly,
       "cPtpClockDefaultDSQualityClass": cPtpClockDefaultDSQualityClass,
       "cPtpClockDefaultDSQualityAccuracy": cPtpClockDefaultDSQualityAccuracy,
       "cPtpClockDefaultDSQualityOffset": cPtpClockDefaultDSQualityOffset,
       "cPtpClockRunningTable": cPtpClockRunningTable,
       "cPtpClockRunningEntry": cPtpClockRunningEntry,
       "cPtpClockRunningDomainIndex": cPtpClockRunningDomainIndex,
       "cPtpClockRunningClockTypeIndex": cPtpClockRunningClockTypeIndex,
       "cPtpClockRunningInstanceIndex": cPtpClockRunningInstanceIndex,
       "cPtpClockRunningState": cPtpClockRunningState,
       "cPtpClockRunningPacketsSent": cPtpClockRunningPacketsSent,
       "cPtpClockRunningPacketsReceived": cPtpClockRunningPacketsReceived,
       "cPtpClockTimePropertiesDSTable": cPtpClockTimePropertiesDSTable,
       "cPtpClockTimePropertiesDSEntry": cPtpClockTimePropertiesDSEntry,
       "cPtpClockTimePropertiesDSDomainIndex": cPtpClockTimePropertiesDSDomainIndex,
       "cPtpClockTimePropertiesDSClockTypeIndex": cPtpClockTimePropertiesDSClockTypeIndex,
       "cPtpClockTimePropertiesDSInstanceIndex": cPtpClockTimePropertiesDSInstanceIndex,
       "cPtpClockTimePropertiesDSCurrentUTCOffsetValid": cPtpClockTimePropertiesDSCurrentUTCOffsetValid,
       "cPtpClockTimePropertiesDSCurrentUTCOffset": cPtpClockTimePropertiesDSCurrentUTCOffset,
       "cPtpClockTimePropertiesDSLeap59": cPtpClockTimePropertiesDSLeap59,
       "cPtpClockTimePropertiesDSLeap61": cPtpClockTimePropertiesDSLeap61,
       "cPtpClockTimePropertiesDSTimeTraceable": cPtpClockTimePropertiesDSTimeTraceable,
       "cPtpClockTimePropertiesDSFreqTraceable": cPtpClockTimePropertiesDSFreqTraceable,
       "cPtpClockTimePropertiesDSPTPTimescale": cPtpClockTimePropertiesDSPTPTimescale,
       "cPtpClockTimePropertiesDSSource": cPtpClockTimePropertiesDSSource,
       "cPtpClockTransDefaultDSTable": cPtpClockTransDefaultDSTable,
       "cPtpClockTransDefaultDSEntry": cPtpClockTransDefaultDSEntry,
       "cPtpClockTransDefaultDSDomainIndex": cPtpClockTransDefaultDSDomainIndex,
       "cPtpClockTransDefaultDSInstanceIndex": cPtpClockTransDefaultDSInstanceIndex,
       "cPtpClockTransDefaultDSClockIdentity": cPtpClockTransDefaultDSClockIdentity,
       "cPtpClockTransDefaultDSNumOfPorts": cPtpClockTransDefaultDSNumOfPorts,
       "cPtpClockTransDefaultDSDelay": cPtpClockTransDefaultDSDelay,
       "cPtpClockTransDefaultDSPrimaryDomain": cPtpClockTransDefaultDSPrimaryDomain,
       "cPtpClockPortTable": cPtpClockPortTable,
       "cPtpClockPortEntry": cPtpClockPortEntry,
       "cPtpClockPortDomainIndex": cPtpClockPortDomainIndex,
       "cPtpClockPortClockTypeIndex": cPtpClockPortClockTypeIndex,
       "cPtpClockPortClockInstanceIndex": cPtpClockPortClockInstanceIndex,
       "cPtpClockPortTablePortNumberIndex": cPtpClockPortTablePortNumberIndex,
       "cPtpClockPortName": cPtpClockPortName,
       "cPtpClockPortRole": cPtpClockPortRole,
       "cPtpClockPortSyncOneStep": cPtpClockPortSyncOneStep,
       "cPtpClockPortCurrentPeerAddressType": cPtpClockPortCurrentPeerAddressType,
       "cPtpClockPortCurrentPeerAddress": cPtpClockPortCurrentPeerAddress,
       "cPtpClockPortNumOfAssociatedPorts": cPtpClockPortNumOfAssociatedPorts,
       "cPtpClockPortBlockGMC": cPtpClockPortBlockGMC,
       "cPtpClockRogueMasterDetect": cPtpClockRogueMasterDetect,
       "cPtpClockPortDSTable": cPtpClockPortDSTable,
       "cPtpClockPortDSEntry": cPtpClockPortDSEntry,
       "cPtpClockPortDSDomainIndex": cPtpClockPortDSDomainIndex,
       "cPtpClockPortDSClockTypeIndex": cPtpClockPortDSClockTypeIndex,
       "cPtpClockPortDSClockInstanceIndex": cPtpClockPortDSClockInstanceIndex,
       "cPtpClockPortDSPortNumberIndex": cPtpClockPortDSPortNumberIndex,
       "cPtpClockPortDSName": cPtpClockPortDSName,
       "cPtpClockPortDSPortIdentity": cPtpClockPortDSPortIdentity,
       "cPtpClockPortDSAnnouncementInterval": cPtpClockPortDSAnnouncementInterval,
       "cPtpClockPortDSAnnounceRctTimeout": cPtpClockPortDSAnnounceRctTimeout,
       "cPtpClockPortDSSyncInterval": cPtpClockPortDSSyncInterval,
       "cPtpClockPortDSMinDelayReqInterval": cPtpClockPortDSMinDelayReqInterval,
       "cPtpClockPortDSPeerDelayReqInterval": cPtpClockPortDSPeerDelayReqInterval,
       "cPtpClockPortDSDelayMech": cPtpClockPortDSDelayMech,
       "cPtpClockPortDSPeerMeanPathDelay": cPtpClockPortDSPeerMeanPathDelay,
       "cPtpClockPortDSGrantDuration": cPtpClockPortDSGrantDuration,
       "cPtpClockPortDSPTPVersion": cPtpClockPortDSPTPVersion,
       "cPtpClockPortRunningTable": cPtpClockPortRunningTable,
       "cPtpClockPortRunningEntry": cPtpClockPortRunningEntry,
       "cPtpClockPortRunningDomainIndex": cPtpClockPortRunningDomainIndex,
       "cPtpClockPortRunningClockTypeIndex": cPtpClockPortRunningClockTypeIndex,
       "cPtpClockPortRunningClockInstanceIndex": cPtpClockPortRunningClockInstanceIndex,
       "cPtpClockPortRunningPortNumberIndex": cPtpClockPortRunningPortNumberIndex,
       "cPtpClockPortRunningName": cPtpClockPortRunningName,
       "cPtpClockPortRunningState": cPtpClockPortRunningState,
       "cPtpClockPortRunningRole": cPtpClockPortRunningRole,
       "cPtpClockPortRunningInterfaceIndex": cPtpClockPortRunningInterfaceIndex,
       "cPtpClockPortRunningIPversion": cPtpClockPortRunningIPversion,
       "cPtpClockPortRunningEncapsulationType": cPtpClockPortRunningEncapsulationType,
       "cPtpClockPortRunningTxMode": cPtpClockPortRunningTxMode,
       "cPtpClockPortRunningRxMode": cPtpClockPortRunningRxMode,
       "cPtpClockPortRunningPacketsReceived": cPtpClockPortRunningPacketsReceived,
       "cPtpClockPortRunningPacketsSent": cPtpClockPortRunningPacketsSent,
       "cPtpClockPortTransDSTable": cPtpClockPortTransDSTable,
       "cPtpClockPortTransDSEntry": cPtpClockPortTransDSEntry,
       "cPtpClockPortTransDSDomainIndex": cPtpClockPortTransDSDomainIndex,
       "cPtpClockPortTransDSInstanceIndex": cPtpClockPortTransDSInstanceIndex,
       "cPtpClockPortTransDSPortNumberIndex": cPtpClockPortTransDSPortNumberIndex,
       "cPtpClockPortTransDSPortIdentity": cPtpClockPortTransDSPortIdentity,
       "cPtpClockPortTransDSlogMinPdelayReqInt": cPtpClockPortTransDSlogMinPdelayReqInt,
       "cPtpClockPortTransDSFaultyFlag": cPtpClockPortTransDSFaultyFlag,
       "cPtpClockPortTransDSPeerMeanPathDelay": cPtpClockPortTransDSPeerMeanPathDelay,
       "cPtpClockPortAssociateTable": cPtpClockPortAssociateTable,
       "cPtpClockPortAssociateEntry": cPtpClockPortAssociateEntry,
       "cPtpClockPortCurrentDomainIndex": cPtpClockPortCurrentDomainIndex,
       "cPtpClockPortCurrentClockTypeIndex": cPtpClockPortCurrentClockTypeIndex,
       "cPtpClockPortCurrentClockInstanceIndex": cPtpClockPortCurrentClockInstanceIndex,
       "cPtpClockPortCurrentPortNumberIndex": cPtpClockPortCurrentPortNumberIndex,
       "cPtpClockPortAssociatePortIndex": cPtpClockPortAssociatePortIndex,
       "cPtpClockPortAssociateAddressType": cPtpClockPortAssociateAddressType,
       "cPtpClockPortAssociateAddress": cPtpClockPortAssociateAddress,
       "cPtpClockPortAssociatePacketsSent": cPtpClockPortAssociatePacketsSent,
       "cPtpClockPortAssociatePacketsReceived": cPtpClockPortAssociatePacketsReceived,
       "cPtpClockPortAssociateInErrors": cPtpClockPortAssociateInErrors,
       "cPtpClockPortAssociateOutErrors": cPtpClockPortAssociateOutErrors,
       "cPtpClockSystemTimePropertiesTable": cPtpClockSystemTimePropertiesTable,
       "cPtpClockSystemTimePropertiesEntry": cPtpClockSystemTimePropertiesEntry,
       "cPtpClockSystemTimePropertiesDomainIndex": cPtpClockSystemTimePropertiesDomainIndex,
       "cPtpClockSystemTimePropertiesClockTypeIndex": cPtpClockSystemTimePropertiesClockTypeIndex,
       "cPtpClockSystemTimePropertiesInstanceIndex": cPtpClockSystemTimePropertiesInstanceIndex,
       "cPtpClockSystemTimePropertiesClockSyntonized": cPtpClockSystemTimePropertiesClockSyntonized,
       "cPtpClockSystemTimePropertiesDomainSyntonized": cPtpClockSystemTimePropertiesDomainSyntonized,
       "cPtpClockSystemTimePropertiesFrequencyOffset": cPtpClockSystemTimePropertiesFrequencyOffset,
       "ciscoPtpMIBConformance": ciscoPtpMIBConformance,
       "ciscoPtpMIBCompliances": ciscoPtpMIBCompliances,
       "ciscoPtpMIBCompliances1": ciscoPtpMIBCompliances1,
       "ciscoPtpMIBCompliances2": ciscoPtpMIBCompliances2,
       "ciscoPtpMIBCompliances3": ciscoPtpMIBCompliances3,
       "ciscoPtpMIBCompliances4": ciscoPtpMIBCompliances4,
       "ciscoPtpMIBCompliances5": ciscoPtpMIBCompliances5,
       "ciscoPtpMIBGroups": ciscoPtpMIBGroups,
       "ciscoPtpMIBSystemInfoGroup": ciscoPtpMIBSystemInfoGroup,
       "ciscoPtpMIBClockCurrentDSGroup": ciscoPtpMIBClockCurrentDSGroup,
       "ciscoPtpMIBClockParentDSGroup": ciscoPtpMIBClockParentDSGroup,
       "ciscoPtpMIBClockDefaultDSGroup": ciscoPtpMIBClockDefaultDSGroup,
       "ciscoPtpMIBClockRunningGroup": ciscoPtpMIBClockRunningGroup,
       "ciscoPtpMIBClockTimepropertiesGroup": ciscoPtpMIBClockTimepropertiesGroup,
       "ciscoPtpMIBClockTranparentDSGroup": ciscoPtpMIBClockTranparentDSGroup,
       "ciscoPtpMIBClockPortGroup": ciscoPtpMIBClockPortGroup,
       "ciscoPtpMIBClockPortDSGroup": ciscoPtpMIBClockPortDSGroup,
       "ciscoPtpMIBClockPortRunningGroup": ciscoPtpMIBClockPortRunningGroup,
       "ciscoPtpMIBClockPortTransDSGroup": ciscoPtpMIBClockPortTransDSGroup,
       "ciscoPtpMIBClockPortAssociateGroup": ciscoPtpMIBClockPortAssociateGroup,
       "ciscoPtpMIBNotificationGroup": ciscoPtpMIBNotificationGroup,
       "ciscoPtpMIBClockSystemTimePropertiesGroup": ciscoPtpMIBClockSystemTimePropertiesGroup}
)
