# SNMP MIB module (CISCO-NTP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NTP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:06 2026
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

ciscoNtpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 168)
)
if mibBuilder.loadTexts:
    ciscoNtpMIB.setRevisions(
        ("2006-07-31 00:00",
         "2004-07-23 00:00",
         "2003-07-29 00:00",
         "2003-07-07 00:00",
         "2002-02-20 00:00",
         "2000-06-16 00:00")
    )
if mibBuilder.loadTexts:
    ciscoNtpMIB.setLastUpdated("200607310000Z")
if mibBuilder.loadTexts:
    ciscoNtpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNtpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNtpMIB.setDescription("This MIB module defines a MIB which provides mechanisms to monitor an NTP server. The MIB is derived from the Technical Report #Management of the NTP with SNMP# TR No. 98-09 authored by A.S. Sethi and Dave Mills in the University of Delaware. Below is a brief overview of NTP system architecture and implementation model. This will help understand the objects defined below and their relationships. NTP Intro: The Network Time Protocol (NTP) Version 3, is used to synchronize timekeeping among a set of distributed time servers and clients. The service model is based on a returnable-time design which depends only on measured clock offsets, but does not require reliable message delivery. The synchronization subnet uses a self-organizing, hierarchical master-slave configuration, with synchronization paths determined by a minimum-weight spanning tree. While multiple masters (primary servers) may exist, there is no requirement for an election protocol. System Archiecture: In the NTP model a number of primary reference sources, synchronized by wire or radio to national standards, are connected to widely accessible resources, such as backbone gateways, and operated as primary time servers. The purpose of NTP is to convey timekeeping information from these servers to other time servers via the Internet and also to cross-check clocks and mitigate errors due to equipment or propagation failures. Some number of local-net hosts or gateways, acting as secondary time servers, run NTP with one or more of the primary servers. In order to reduce the protocol overhead, the secondary servers distribute time via NTP to the remaining local-net hosts. In the interest of reliability, selected hosts can be equipped with less accurate but less expensive radio clocks and used for backup in case of failure of the primary and/or secondary servers or communication paths between them. NTP is designed to produce three products: clock offset, round-trip delay and dispersion, all of which are relative to a selected reference clock. Clock offset represents the amount to adjust the local clock to bring it into correspondence with the reference clock. Roundtrip delay provides the capability to launch a message to arrive at the reference clock at a specified time. Dispersion represents the maximum error of the local clock relative to the reference clock. Since most host time servers will synchronize via another peer time server, there are two components in each of these three products, those determined by the peer relative to the primary reference source of standard time and those measured by the host relative to the peer. Each of these components are maintained separately in the protocol in order to facilitate error control and management of the subnet itself. They provide not only precision measurements of offset and delay, but also definitive maximum error bounds, so that the user interface can determine not only the time, but the quality of the time as well. Implementation Model: In what may be the most common client/server model a client sends an NTP message to one or more servers and processes the replies as received. The server interchanges addresses and ports, overwrites certain fields in the message, recalculates the checksum and returns the message immediately. Information included in the NTP message allows the client to determine the server time with respect to local time and adjust the local clock accordingly. In addition, the message includes information to calculate the expected timekeeping accuracy and reliability, as well as select the best from possibly several servers. While the client/server model may suffice for use on local nets involving a public server and perhaps many workstation clients, the full generality of NTP requires distributed participation of a number of client/servers or peers arranged in a dynamically reconfigurable, hierarchically distributed configuration. It also requires sophisticated algorithms for association management, data manipulation and local-clock control. Glossary: 1. Host: Refers to an instantiation of the NTP protocol on a local processor. 2. Peer: Refers to an instantiation of the NTP protocol on a remote processor connected by a network path from the local host.")


# Types definitions


# TEXTUAL-CONVENTIONS



class NTPTimeStamp(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8

    if mibBuilder.loadTexts:
        description = "NTP timestamps are represented as a 64-bit unsigned fixed-point number, in seconds relative to 00:00 on 1 January 1900. The integer part is in the first 32 bits and the fraction part is in the last 32 bits."
    if mibBuilder.loadTexts:
        reference = "D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 3.1"


class NTPLeapIndicator(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noWarning", 0),
          ("addSecond", 1),
          ("subtractSecond", 2),
          ("alarm", 3))
    )

    if mibBuilder.loadTexts:
        description = "This is a two-bit code warning of an impending leap second to be inserted in the NTP timescale. The bits are set before 23:59 on the day of insertion and reset after 00:00 on the following day. This causes the number of seconds (rollover interval) in the day of insertion to be increased or decreased by one. The two bits are coded as below, 00, no warning 01, last minute has 61 seconds 10, last minute has 59 seconds 11, alarm condition (clock not synchronized)"
    if mibBuilder.loadTexts:
        reference = "D.L. Mills, 'Network Time Protocol(Version 3)', RFC-1305, March 1992, Section 3.2.1"


class NTPSignedTimeValue(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4

    if mibBuilder.loadTexts:
        description = "The time in seconds that could represent signed quantities like time delay with respect to some source. This textual-convention is specific to Cisco implementation of NTP where 32-bit integers are used for such quantities. The signed integer part is in the first 16 bits and the fraction part is in the last 16 bits."
    if mibBuilder.loadTexts:
        reference = "D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Sections 2, 3.2.1"


class NTPUnsignedTimeValue(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4

    if mibBuilder.loadTexts:
        description = "The time in seconds that could represent unsigned quantities like maximum error of the local clock with respect to some source. This textual-convention is specific to Cisco implementation of NTP where 32-bit integers are used for such quantities. The unsigned integer part is in the first 16 bits and the fraction part is in the last 16 bits."
    if mibBuilder.loadTexts:
        reference = "D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Sections 2, 3.2.1"


class NTPStratum(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "Indicates the stratum of the clock. The stratum defines the accuracy of a time server. Higher the stratum, lower the accuracy. 0, unspecified 1, primary reference (e.g., calibrated atomic clock, radio clock) 2-255, secondary reference (via NTP)"
    if mibBuilder.loadTexts:
        reference = "D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 2.2"


class NTPRefId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4

    if mibBuilder.loadTexts:
        description = "The reference clock identifier. In the case of stratum 0 (unspecified) or stratum 1 (primary reference source), this is a four-octet, left-justified, zero-padded ASCII string as defined in RFC-1305. In the case of stratum 2 and greater (secondary reference) this is the four-octet Internet address of the peer selected for synchronization. Some examples of stratum 0 identifiers are, DCN, DCN routing protocol NIST, NIST public modem TSP, TSP time protocol DTS, Digital Time Service Some examples of stratum 1 identifiers are, ATOM, Atomic clock (calibrated) VLF, VLF radio (OMEGA,, etc.) LORC, LORAN-C radionavigation GOES, GOES UHF environment satellite GPS, GPS UHF satellite positioning"
    if mibBuilder.loadTexts:
        reference = "D.L. Mills, Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 3.2.1"


class NTPPollInterval(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-20, 20),
    )

    if mibBuilder.loadTexts:
        description = "The minimum interval between transmitted NTP messages, in seconds as a power of two. For instance, a value of six indicates a minimum interval of 64 seconds."


class NTPAssocIdentifier(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The association identifier of the peer. Every peer with which an NTP server is associated with is identified by an association identifier."


# MIB Managed Objects in the order of their OIDs

_CiscoNtpMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoNtpMIBNotifs = _CiscoNtpMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 0)
)
_CiscoNtpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNtpMIBObjects = _CiscoNtpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1)
)
_CntpSystem_ObjectIdentity = ObjectIdentity
cntpSystem = _CntpSystem_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1)
)
_CntpSysLeap_Type = NTPLeapIndicator
_CntpSysLeap_Object = MibScalar
cntpSysLeap = _CntpSysLeap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 1),
    _CntpSysLeap_Type()
)
cntpSysLeap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cntpSysLeap.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysLeap.setDescription("Two-bit code warning of an impending leap second to be inserted in the NTP timescale. This object can be set only when the cntpSysStratum has a value of 1.")
_CntpSysStratum_Type = NTPStratum
_CntpSysStratum_Object = MibScalar
cntpSysStratum = _CntpSysStratum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 2),
    _CntpSysStratum_Type()
)
cntpSysStratum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cntpSysStratum.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysStratum.setDescription("The stratum of the local clock. If the value is set to 1, i.e., this is a primary reference, then the Primary-Clock procedure described in Section 3.4.6, in RFC-1305 is invoked.")


class _CntpSysPrecision_Type(Integer32):
    """Custom type cntpSysPrecision based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-20, 20),
    )


_CntpSysPrecision_Type.__name__ = "Integer32"
_CntpSysPrecision_Object = MibScalar
cntpSysPrecision = _CntpSysPrecision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 3),
    _CntpSysPrecision_Type()
)
cntpSysPrecision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpSysPrecision.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysPrecision.setDescription("Signed integer indicating the precision of the system clock, in seconds to the nearest power of two. The value must be rounded to the next larger power of two; for instance, a 50-Hz (20 ms) or 60-Hz (16.67 ms) power-frequency clock would be assigned the value -5 (31.25 ms), while a 1000-Hz (1 ms) crystal-controlled clock would be assigned the value -9 (1.95 ms).")
_CntpSysRootDelay_Type = NTPSignedTimeValue
_CntpSysRootDelay_Object = MibScalar
cntpSysRootDelay = _CntpSysRootDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 4),
    _CntpSysRootDelay_Type()
)
cntpSysRootDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpSysRootDelay.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysRootDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpSysRootDelay.setReference("D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Sections 2.2, 3.2.1")
if mibBuilder.loadTexts:
    cntpSysRootDelay.setDescription("A signed fixed-point number indicating the total round-trip delay in seconds, to the primary reference source at the root of the synchronization subnet.")
_CntpSysRootDispersion_Type = NTPUnsignedTimeValue
_CntpSysRootDispersion_Object = MibScalar
cntpSysRootDispersion = _CntpSysRootDispersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 5),
    _CntpSysRootDispersion_Type()
)
cntpSysRootDispersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpSysRootDispersion.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysRootDispersion.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpSysRootDispersion.setReference("D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Sections 2, 2.2, 3.2.1")
if mibBuilder.loadTexts:
    cntpSysRootDispersion.setDescription("The maximum error in seconds, relative to the primary reference source at the root of the synchronization subnet. Only positive values greater than zero are possible.")
_CntpSysRefId_Type = NTPRefId
_CntpSysRefId_Object = MibScalar
cntpSysRefId = _CntpSysRefId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 6),
    _CntpSysRefId_Type()
)
cntpSysRefId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpSysRefId.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysRefId.setDescription("The reference identifier of the local clock.")
_CntpSysRefTime_Type = NTPTimeStamp
_CntpSysRefTime_Object = MibScalar
cntpSysRefTime = _CntpSysRefTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 7),
    _CntpSysRefTime_Type()
)
cntpSysRefTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpSysRefTime.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysRefTime.setDescription("The local time when the local clock was last updated. If the local clock has never been synchronized, the value is zero.")
_CntpSysPoll_Type = NTPPollInterval
_CntpSysPoll_Object = MibScalar
cntpSysPoll = _CntpSysPoll_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 8),
    _CntpSysPoll_Type()
)
cntpSysPoll.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpSysPoll.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysPoll.setDescription("The interval at which the NTP server polls other NTP servers to synchronize its clock.")
_CntpSysPeer_Type = NTPAssocIdentifier
_CntpSysPeer_Object = MibScalar
cntpSysPeer = _CntpSysPeer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 9),
    _CntpSysPeer_Type()
)
cntpSysPeer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpSysPeer.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysPeer.setDescription("The current synchronization source. This will contain the unique association identifier cntpPeersAssocId of the corresponding peer entry in the cntpPeersVarTable of the peer acting as the synchronization source. If there is no peer, the value will be 0.")
_CntpSysClock_Type = NTPTimeStamp
_CntpSysClock_Object = MibScalar
cntpSysClock = _CntpSysClock_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 10),
    _CntpSysClock_Type()
)
cntpSysClock.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpSysClock.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysClock.setDescription("The current local time. Local time is derived from the hardware clock of the particular machine and increments at intervals depending on the design used.")


class _CntpSysSrvStatus_Type(Integer32):
    """Custom type cntpSysSrvStatus based on Integer32"""
    defaultValue = 1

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
        *(("unknown", 1),
          ("notRunning", 2),
          ("notSynchronized", 3),
          ("syncToLocal", 4),
          ("syncToRefclock", 5),
          ("syncToRemoteServer", 6))
    )


_CntpSysSrvStatus_Type.__name__ = "Integer32"
_CntpSysSrvStatus_Object = MibScalar
cntpSysSrvStatus = _CntpSysSrvStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 1, 11),
    _CntpSysSrvStatus_Type()
)
cntpSysSrvStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpSysSrvStatus.setStatus("current")
if mibBuilder.loadTexts:
    cntpSysSrvStatus.setDescription("Current state of the NTP server with values coded as follows: 1: server status is unknown 2: server is not running 3: server is not synchronized to any time source 4: server is synchronized to its own local clock 5: server is synchronized to a local hardware refclock (e.g. GPS) 6: server is synchronized to a remote NTP server")
_CntpPeers_ObjectIdentity = ObjectIdentity
cntpPeers = _CntpPeers_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2)
)
_CntpPeersVarTable_Object = MibTable
cntpPeersVarTable = _CntpPeersVarTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cntpPeersVarTable.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersVarTable.setDescription("This table provides information on the peers with which the local NTP server has associations. The peers are also NTP servers but running on different hosts.")
_CntpPeersVarEntry_Object = MibTableRow
cntpPeersVarEntry = _CntpPeersVarEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1)
)
cntpPeersVarEntry.setIndexNames(
    (0, "CISCO-NTP-MIB", "cntpPeersAssocId"),
)
if mibBuilder.loadTexts:
    cntpPeersVarEntry.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersVarEntry.setDescription("Each peers' entry provides NTP information retrieved from a particular peer NTP server. Each peer is identified by a unique association identifier. Entries are automatically created when the user configures the NTP server to be associated with remote peers. Similarly entries are deleted when the user removes the peer association from the NTP server. Entries can also be created by the management station by setting values for the following objects: cntpPeersPeerAddress or cntpPeersPeerName, cntpPeersHostAddress and cntpPeersMode and making the cntpPeersEntryStatus as active(1). At the least, the management station has to set a value for cntpPeersPeerAddress or cntpPeersPeerName to make the row active.")
_CntpPeersAssocId_Type = NTPAssocIdentifier
_CntpPeersAssocId_Object = MibTableColumn
cntpPeersAssocId = _CntpPeersAssocId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 1),
    _CntpPeersAssocId_Type()
)
cntpPeersAssocId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cntpPeersAssocId.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersAssocId.setDescription("An integer value greater than 0 that uniquely identifies a peer with which the local NTP server is associated.")
_CntpPeersConfigured_Type = TruthValue
_CntpPeersConfigured_Object = MibTableColumn
cntpPeersConfigured = _CntpPeersConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 2),
    _CntpPeersConfigured_Type()
)
cntpPeersConfigured.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersConfigured.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersConfigured.setDescription("This is a bit indicating that the association was created from configuration information and should not be de-associated even if the peer becomes unreachable.")
_CntpPeersPeerAddress_Type = IpAddress
_CntpPeersPeerAddress_Object = MibTableColumn
cntpPeersPeerAddress = _CntpPeersPeerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 3),
    _CntpPeersPeerAddress_Type()
)
cntpPeersPeerAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cntpPeersPeerAddress.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersPeerAddress.setDescription("The IP address of the peer. When creating a new association, a value should be set either for this object or the corresponding instance of cntpPeersPeerName, before the row is made active.")


class _CntpPeersPeerPort_Type(Integer32):
    """Custom type cntpPeersPeerPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CntpPeersPeerPort_Type.__name__ = "Integer32"
_CntpPeersPeerPort_Object = MibTableColumn
cntpPeersPeerPort = _CntpPeersPeerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 4),
    _CntpPeersPeerPort_Type()
)
cntpPeersPeerPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersPeerPort.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersPeerPort.setDescription("The UDP port number on which the peer receives NTP messages.")
_CntpPeersHostAddress_Type = IpAddress
_CntpPeersHostAddress_Object = MibTableColumn
cntpPeersHostAddress = _CntpPeersHostAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 5),
    _CntpPeersHostAddress_Type()
)
cntpPeersHostAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cntpPeersHostAddress.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersHostAddress.setDescription("The IP address of the local host. Multi-homing can be supported using this object.")


class _CntpPeersHostPort_Type(Integer32):
    """Custom type cntpPeersHostPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CntpPeersHostPort_Type.__name__ = "Integer32"
_CntpPeersHostPort_Object = MibTableColumn
cntpPeersHostPort = _CntpPeersHostPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 6),
    _CntpPeersHostPort_Type()
)
cntpPeersHostPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersHostPort.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersHostPort.setDescription("The UDP port number on which the local host receives NTP messages.")
_CntpPeersLeap_Type = NTPLeapIndicator
_CntpPeersLeap_Object = MibTableColumn
cntpPeersLeap = _CntpPeersLeap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 7),
    _CntpPeersLeap_Type()
)
cntpPeersLeap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersLeap.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersLeap.setDescription("Two-bit code warning of an impending leap second to be inserted in the NTP timescale of the peer.")


class _CntpPeersMode_Type(Integer32):
    """Custom type cntpPeersMode based on Integer32"""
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
              7)
        )
    )
    namedValues = NamedValues(
        *(("unspecified", 0),
          ("symmetricActive", 1),
          ("symmetricPassive", 2),
          ("client", 3),
          ("server", 4),
          ("broadcast", 5),
          ("reservedControl", 6),
          ("reservedPrivate", 7))
    )


_CntpPeersMode_Type.__name__ = "Integer32"
_CntpPeersMode_Object = MibTableColumn
cntpPeersMode = _CntpPeersMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 8),
    _CntpPeersMode_Type()
)
cntpPeersMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cntpPeersMode.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersMode.setReference("D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 3.3")
if mibBuilder.loadTexts:
    cntpPeersMode.setDescription("The association mode of the NTP server, with values coded as follows, 0, unspecified 1, symmetric active - A host operating in this mode sends periodic messages regardless of the reachability state or stratum of its peer. By operating in this mode the host announces its willingness to synchronize and be synchronized by the peer 2, symmetric passive - This type of association is ordinarily created upon arrival of a message from a peer operating in the symmetric active mode and persists only as long as the peer is reachable and operating at a stratum level less than or equal to the host; otherwise, the association is dissolved. However, the association will always persist until at least one message has been sent in reply. By operating in this mode the host announces its willingness to synchronize and be synchronized by the peer 3, client - A host operating in this mode sends periodic messages regardless of the reachability state or stratum of its peer. By operating in this mode the host, usually a LAN workstation, announces its willingness to be synchronized by, but not to synchronize the peer 4, server - This type of association is ordinarily created upon arrival of a client request message and exists only in order to reply to that request, after which the association is dissolved. By operating in this mode the host, usually a LAN time server, announces its willingness to synchronize, but not to be synchronized by the peer 5, broadcast - A host operating in this mode sends periodic messages regardless of the reachability state or stratum of the peers. By operating in this mode the host, usually a LAN time server operating on a high-speed broadcast medium, announces its willingness to synchronize all of the peers, but not to be synchronized by any of them 6, reserved for NTP control messages 7, reserved for private use. When creating a new peer association, if no value is specified for this object, it defaults to symmetricActive(1).")
_CntpPeersStratum_Type = NTPStratum
_CntpPeersStratum_Object = MibTableColumn
cntpPeersStratum = _CntpPeersStratum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 9),
    _CntpPeersStratum_Type()
)
cntpPeersStratum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersStratum.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersStratum.setDescription("The stratum of the peer clock.")
_CntpPeersPeerPoll_Type = NTPPollInterval
_CntpPeersPeerPoll_Object = MibTableColumn
cntpPeersPeerPoll = _CntpPeersPeerPoll_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 10),
    _CntpPeersPeerPoll_Type()
)
cntpPeersPeerPoll.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersPeerPoll.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersPeerPoll.setDescription("The interval at which the peer polls the local host.")
_CntpPeersHostPoll_Type = NTPPollInterval
_CntpPeersHostPoll_Object = MibTableColumn
cntpPeersHostPoll = _CntpPeersHostPoll_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 11),
    _CntpPeersHostPoll_Type()
)
cntpPeersHostPoll.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersHostPoll.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersHostPoll.setDescription("The interval at which the local host polls the peer.")


class _CntpPeersPrecision_Type(Integer32):
    """Custom type cntpPeersPrecision based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-20, 20),
    )


_CntpPeersPrecision_Type.__name__ = "Integer32"
_CntpPeersPrecision_Object = MibTableColumn
cntpPeersPrecision = _CntpPeersPrecision_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 12),
    _CntpPeersPrecision_Type()
)
cntpPeersPrecision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersPrecision.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersPrecision.setDescription("Signed integer indicating the precision of the peer clock, in seconds to the nearest power of two. The value must be rounded to the next larger power of two; for instance, a 50-Hz (20 ms) or 60-Hz (16.67 ms) power-frequency clock would be assigned the value -5 (31.25 ms), while a 1000-Hz (1 ms) crystal-controlled clock would be assigned the value -9 (1.95 ms).")
_CntpPeersRootDelay_Type = NTPSignedTimeValue
_CntpPeersRootDelay_Object = MibTableColumn
cntpPeersRootDelay = _CntpPeersRootDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 13),
    _CntpPeersRootDelay_Type()
)
cntpPeersRootDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersRootDelay.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersRootDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpPeersRootDelay.setDescription("A signed fixed-point number indicating the total round-trip delay in seconds, from the peer to the primary reference source at the root of the synchronization subnet.")
_CntpPeersRootDispersion_Type = NTPUnsignedTimeValue
_CntpPeersRootDispersion_Object = MibTableColumn
cntpPeersRootDispersion = _CntpPeersRootDispersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 14),
    _CntpPeersRootDispersion_Type()
)
cntpPeersRootDispersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersRootDispersion.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersRootDispersion.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpPeersRootDispersion.setDescription("The maximum error in seconds, of the peer clock relative to the primary reference source at the root of the synchronization subnet. Only positive values greater than zero are possible.")
_CntpPeersRefId_Type = NTPRefId
_CntpPeersRefId_Object = MibTableColumn
cntpPeersRefId = _CntpPeersRefId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 15),
    _CntpPeersRefId_Type()
)
cntpPeersRefId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersRefId.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersRefId.setDescription("The reference identifier of the peer.")
_CntpPeersRefTime_Type = NTPTimeStamp
_CntpPeersRefTime_Object = MibTableColumn
cntpPeersRefTime = _CntpPeersRefTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 16),
    _CntpPeersRefTime_Type()
)
cntpPeersRefTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersRefTime.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersRefTime.setDescription("The local time at the peer when its clock was last updated. If the peer clock has never been synchronized, the value is zero.")
_CntpPeersOrgTime_Type = NTPTimeStamp
_CntpPeersOrgTime_Object = MibTableColumn
cntpPeersOrgTime = _CntpPeersOrgTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 17),
    _CntpPeersOrgTime_Type()
)
cntpPeersOrgTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersOrgTime.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersOrgTime.setDescription("The local time at the peer, when its latest NTP message was sent. If the peer becomes unreachable the value is set to zero.")
_CntpPeersReceiveTime_Type = NTPTimeStamp
_CntpPeersReceiveTime_Object = MibTableColumn
cntpPeersReceiveTime = _CntpPeersReceiveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 18),
    _CntpPeersReceiveTime_Type()
)
cntpPeersReceiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersReceiveTime.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersReceiveTime.setDescription("The local time, when the latest NTP message from the peer arrived. If the peer becomes unreachable the value is set to zero.")
_CntpPeersTransmitTime_Type = NTPTimeStamp
_CntpPeersTransmitTime_Object = MibTableColumn
cntpPeersTransmitTime = _CntpPeersTransmitTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 19),
    _CntpPeersTransmitTime_Type()
)
cntpPeersTransmitTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersTransmitTime.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersTransmitTime.setDescription("The local time at which the NTP message departed the sender.")


class _CntpPeersUpdateTime_Type(Integer32):
    """Custom type cntpPeersUpdateTime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CntpPeersUpdateTime_Type.__name__ = "Integer32"
_CntpPeersUpdateTime_Object = MibTableColumn
cntpPeersUpdateTime = _CntpPeersUpdateTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 20),
    _CntpPeersUpdateTime_Type()
)
cntpPeersUpdateTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersUpdateTime.setStatus("deprecated")
if mibBuilder.loadTexts:
    cntpPeersUpdateTime.setDescription("The local time, when the most recent NTP message was received from the peer that was used to calculate the skew dispersion. This represents only the 32-bit integer part of the NTPTimestamp.")


class _CntpPeersReach_Type(Integer32):
    """Custom type cntpPeersReach based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CntpPeersReach_Type.__name__ = "Integer32"
_CntpPeersReach_Object = MibTableColumn
cntpPeersReach = _CntpPeersReach_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 21),
    _CntpPeersReach_Type()
)
cntpPeersReach.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersReach.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersReach.setReference("D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 3.2.3")
if mibBuilder.loadTexts:
    cntpPeersReach.setDescription("A shift register of used to determine the reachability status of the peer, with bits entering from the least significant (rightmost) end. A peer is considered reachable if at least one bit in this register is set to one i.e, if the value of this object is non-zero. The data in the shift register would be populated by the NTP protocol procedures.")


class _CntpPeersTimer_Type(Integer32):
    """Custom type cntpPeersTimer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CntpPeersTimer_Type.__name__ = "Integer32"
_CntpPeersTimer_Object = MibTableColumn
cntpPeersTimer = _CntpPeersTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 22),
    _CntpPeersTimer_Type()
)
cntpPeersTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersTimer.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpPeersTimer.setReference("D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 3.2.3")
if mibBuilder.loadTexts:
    cntpPeersTimer.setDescription("The interval in seconds, between transmitted NTP messages from the local host to the peer.")
_CntpPeersOffset_Type = NTPSignedTimeValue
_CntpPeersOffset_Object = MibTableColumn
cntpPeersOffset = _CntpPeersOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 23),
    _CntpPeersOffset_Type()
)
cntpPeersOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersOffset.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersOffset.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpPeersOffset.setReference("D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 3.2.5")
if mibBuilder.loadTexts:
    cntpPeersOffset.setDescription("The estimated offset of the peer clock relative to the local clock, in seconds. The host determines the value of this object using the NTP clock-filter algorithm.")
_CntpPeersDelay_Type = NTPSignedTimeValue
_CntpPeersDelay_Object = MibTableColumn
cntpPeersDelay = _CntpPeersDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 24),
    _CntpPeersDelay_Type()
)
cntpPeersDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersDelay.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpPeersDelay.setReference("D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 3.2.5")
if mibBuilder.loadTexts:
    cntpPeersDelay.setDescription("The estimated round-trip delay of the peer clock relative to the local clock over the network path between them, in seconds. The host determines the value of this object using the NTP clock-filter algorithm.")
_CntpPeersDispersion_Type = NTPUnsignedTimeValue
_CntpPeersDispersion_Object = MibTableColumn
cntpPeersDispersion = _CntpPeersDispersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 25),
    _CntpPeersDispersion_Type()
)
cntpPeersDispersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersDispersion.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersDispersion.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpPeersDispersion.setReference("D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 3.2.5")
if mibBuilder.loadTexts:
    cntpPeersDispersion.setDescription("The estimated maximum error of the peer clock relative to the local clock over the network path between them, in seconds. The host determines the value of this object using the NTP clock-filter algorithm.")
_CntpPeersFilterValidEntries_Type = Gauge32
_CntpPeersFilterValidEntries_Object = MibTableColumn
cntpPeersFilterValidEntries = _CntpPeersFilterValidEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 26),
    _CntpPeersFilterValidEntries_Type()
)
cntpPeersFilterValidEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersFilterValidEntries.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersFilterValidEntries.setDescription("The number of valid entries for a peer in the Filter Register Table. Since, the Filter Register Table is optional, this object will have a value 0 if the Filter Register Table is not implemented.")
_CntpPeersEntryStatus_Type = RowStatus
_CntpPeersEntryStatus_Object = MibTableColumn
cntpPeersEntryStatus = _CntpPeersEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 27),
    _CntpPeersEntryStatus_Type()
)
cntpPeersEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cntpPeersEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersEntryStatus.setDescription("The status object for this row. When a management station is creating a new row, it should set the value for cntpPeersPeerAddress at least, before the row can be made active(1).")
_CntpPeersUpdateTimeRev1_Type = Unsigned32
_CntpPeersUpdateTimeRev1_Object = MibTableColumn
cntpPeersUpdateTimeRev1 = _CntpPeersUpdateTimeRev1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 28),
    _CntpPeersUpdateTimeRev1_Type()
)
cntpPeersUpdateTimeRev1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpPeersUpdateTimeRev1.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersUpdateTimeRev1.setDescription("The local time, when the most recent NTP message was received from the peer that was used to calculate the skew dispersion. This represents only the 32-bit integer part of the NTPTimestamp.")


class _CntpPeersPrefPeer_Type(TruthValue):
    """Custom type cntpPeersPrefPeer based on TruthValue"""
    defaultValue = 2


_CntpPeersPrefPeer_Type.__name__ = "TruthValue"
_CntpPeersPrefPeer_Object = MibTableColumn
cntpPeersPrefPeer = _CntpPeersPrefPeer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 29),
    _CntpPeersPrefPeer_Type()
)
cntpPeersPrefPeer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cntpPeersPrefPeer.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersPrefPeer.setDescription("This object specifies whether this peer is the preferred one over the others. By default, when the value of this object is 'false', NTP chooses the peer with which to synchronize the time on the local system. If this object is set to 'true', NTP will choose the corresponding peer to synchronize the time with. If multiple entries have this object set to 'true', NTP will choose the first one to be set. This object is a means to override the selection of the peer by NTP.")


class _CntpPeersPeerType_Type(InetAddressType):
    """Custom type cntpPeersPeerType based on InetAddressType"""
    defaultValue = 1


_CntpPeersPeerType_Type.__name__ = "InetAddressType"
_CntpPeersPeerType_Object = MibTableColumn
cntpPeersPeerType = _CntpPeersPeerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 30),
    _CntpPeersPeerType_Type()
)
cntpPeersPeerType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cntpPeersPeerType.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersPeerType.setDescription("Represents the type of the corresponding instance of cntpPeersPeerName object.")
_CntpPeersPeerName_Type = InetAddress
_CntpPeersPeerName_Object = MibTableColumn
cntpPeersPeerName = _CntpPeersPeerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 2, 1, 1, 31),
    _CntpPeersPeerName_Type()
)
cntpPeersPeerName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cntpPeersPeerName.setStatus("current")
if mibBuilder.loadTexts:
    cntpPeersPeerName.setDescription("The address of the peer. When creating a new association, a value must be set for either this object or the corresponding instance of cntpPeersPeerAddress object, before the row is made active.")
_CntpFilter_ObjectIdentity = ObjectIdentity
cntpFilter = _CntpFilter_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 3)
)
_CntpFilterRegisterTable_Object = MibTable
cntpFilterRegisterTable = _CntpFilterRegisterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cntpFilterRegisterTable.setStatus("current")
if mibBuilder.loadTexts:
    cntpFilterRegisterTable.setReference("D.L. Mills, 'Network Time Protocol (Version 3)', RFC-1305, March 1992, Section 3.2.5")
if mibBuilder.loadTexts:
    cntpFilterRegisterTable.setDescription("The following table contains NTP state variables used by the NTP clock filter and selection algorithms. This table depicts a shift register. Each stage in the shift register is a 3-tuple consisting of the measured clock offset, measured clock delay and measured clock dispersion associated with a single observation. An important factor affecting the accuracy and reliability of time distribution is the complex of algorithms used to reduce the effect of statistical errors and falsetickers due to failure of various subnet components, reference sources or propagation media. The NTP clock-filter and selection algorithms are designed to do exactly this. The objects in the filter register table below are used by these algorthims to minimize the error in the calculated time.")
_CntpFilterRegisterEntry_Object = MibTableRow
cntpFilterRegisterEntry = _CntpFilterRegisterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 3, 2, 1)
)
cntpFilterRegisterEntry.setIndexNames(
    (0, "CISCO-NTP-MIB", "cntpPeersAssocId"),
    (0, "CISCO-NTP-MIB", "cntpFilterIndex"),
)
if mibBuilder.loadTexts:
    cntpFilterRegisterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cntpFilterRegisterEntry.setDescription("Each entry corresponds to one stage of the shift register, i.e., one reading of the variables clock delay, clock offset and clock dispersion. Entries are automatically created whenever a peer is configured and deleted when the peer is removed.")


class _CntpFilterIndex_Type(Integer32):
    """Custom type cntpFilterIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_CntpFilterIndex_Type.__name__ = "Integer32"
_CntpFilterIndex_Object = MibTableColumn
cntpFilterIndex = _CntpFilterIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 3, 2, 1, 1),
    _CntpFilterIndex_Type()
)
cntpFilterIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cntpFilterIndex.setStatus("current")
if mibBuilder.loadTexts:
    cntpFilterIndex.setDescription("An integer value in the specified range that is used to index into the table. The size of the table is fixed at 8. Each entry identifies a particular reading of the clock filter variables in the shift register. Entries are added starting at index 1. The index wraps back to 1 when it reaches 8. When the index wraps back, the new entries will overwrite the old entries effectively deleting the old entry.")
_CntpFilterPeersOffset_Type = NTPSignedTimeValue
_CntpFilterPeersOffset_Object = MibTableColumn
cntpFilterPeersOffset = _CntpFilterPeersOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 3, 2, 1, 2),
    _CntpFilterPeersOffset_Type()
)
cntpFilterPeersOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpFilterPeersOffset.setStatus("current")
if mibBuilder.loadTexts:
    cntpFilterPeersOffset.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpFilterPeersOffset.setDescription("The offset of the peer clock relative to the local clock in seconds.")
_CntpFilterPeersDelay_Type = NTPSignedTimeValue
_CntpFilterPeersDelay_Object = MibTableColumn
cntpFilterPeersDelay = _CntpFilterPeersDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 3, 2, 1, 3),
    _CntpFilterPeersDelay_Type()
)
cntpFilterPeersDelay.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpFilterPeersDelay.setStatus("current")
if mibBuilder.loadTexts:
    cntpFilterPeersDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpFilterPeersDelay.setDescription("Round-trip delay of the peer clock relative to the local clock over the network path between them, in seconds. This variable can take on both positive and negative values, depending on clock precision and skew-error accumulation.")
_CntpFilterPeersDispersion_Type = NTPUnsignedTimeValue
_CntpFilterPeersDispersion_Object = MibTableColumn
cntpFilterPeersDispersion = _CntpFilterPeersDispersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 1, 3, 2, 1, 4),
    _CntpFilterPeersDispersion_Type()
)
cntpFilterPeersDispersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cntpFilterPeersDispersion.setStatus("current")
if mibBuilder.loadTexts:
    cntpFilterPeersDispersion.setUnits("seconds")
if mibBuilder.loadTexts:
    cntpFilterPeersDispersion.setDescription("The maximum error of the peer clock relative to the local clock over the network path between them, in seconds. Only positive values greater than zero are possible.")
_CiscoNtpMIBConformance_ObjectIdentity = ObjectIdentity
ciscoNtpMIBConformance = _CiscoNtpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2)
)
_CiscoNtpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoNtpMIBCompliances = _CiscoNtpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 1)
)
_CiscoNtpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoNtpMIBGroups = _CiscoNtpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 2)
)

# Managed Objects groups

ciscoNtpSysGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 2, 1)
)
ciscoNtpSysGroup.setObjects(
      *(("CISCO-NTP-MIB", "cntpSysLeap"),
        ("CISCO-NTP-MIB", "cntpSysStratum"),
        ("CISCO-NTP-MIB", "cntpSysPrecision"),
        ("CISCO-NTP-MIB", "cntpSysRootDelay"),
        ("CISCO-NTP-MIB", "cntpSysRootDispersion"),
        ("CISCO-NTP-MIB", "cntpSysRefId"),
        ("CISCO-NTP-MIB", "cntpSysRefTime"),
        ("CISCO-NTP-MIB", "cntpSysPoll"),
        ("CISCO-NTP-MIB", "cntpSysPeer"),
        ("CISCO-NTP-MIB", "cntpSysClock"))
)
if mibBuilder.loadTexts:
    ciscoNtpSysGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNtpSysGroup.setDescription("The NTP system variables.")

ciscoNtpPeersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 2, 2)
)
ciscoNtpPeersGroup.setObjects(
      *(("CISCO-NTP-MIB", "cntpPeersConfigured"),
        ("CISCO-NTP-MIB", "cntpPeersPeerAddress"),
        ("CISCO-NTP-MIB", "cntpPeersPeerPort"),
        ("CISCO-NTP-MIB", "cntpPeersHostAddress"),
        ("CISCO-NTP-MIB", "cntpPeersHostPort"),
        ("CISCO-NTP-MIB", "cntpPeersLeap"),
        ("CISCO-NTP-MIB", "cntpPeersMode"),
        ("CISCO-NTP-MIB", "cntpPeersStratum"),
        ("CISCO-NTP-MIB", "cntpPeersPeerPoll"),
        ("CISCO-NTP-MIB", "cntpPeersHostPoll"),
        ("CISCO-NTP-MIB", "cntpPeersPrecision"),
        ("CISCO-NTP-MIB", "cntpPeersRootDelay"),
        ("CISCO-NTP-MIB", "cntpPeersRootDispersion"),
        ("CISCO-NTP-MIB", "cntpPeersRefId"),
        ("CISCO-NTP-MIB", "cntpPeersRefTime"),
        ("CISCO-NTP-MIB", "cntpPeersOrgTime"),
        ("CISCO-NTP-MIB", "cntpPeersReceiveTime"),
        ("CISCO-NTP-MIB", "cntpPeersTransmitTime"),
        ("CISCO-NTP-MIB", "cntpPeersUpdateTime"),
        ("CISCO-NTP-MIB", "cntpPeersReach"),
        ("CISCO-NTP-MIB", "cntpPeersTimer"),
        ("CISCO-NTP-MIB", "cntpPeersOffset"),
        ("CISCO-NTP-MIB", "cntpPeersDelay"),
        ("CISCO-NTP-MIB", "cntpPeersDispersion"),
        ("CISCO-NTP-MIB", "cntpPeersFilterValidEntries"),
        ("CISCO-NTP-MIB", "cntpPeersEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoNtpPeersGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoNtpPeersGroup.setDescription("The NTP peer variables.")

ciscoNtpFilterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 2, 3)
)
ciscoNtpFilterGroup.setObjects(
      *(("CISCO-NTP-MIB", "cntpFilterPeersOffset"),
        ("CISCO-NTP-MIB", "cntpFilterPeersDelay"),
        ("CISCO-NTP-MIB", "cntpFilterPeersDispersion"))
)
if mibBuilder.loadTexts:
    ciscoNtpFilterGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNtpFilterGroup.setDescription("The NTP clock-filter variables.")

ciscoNtpPeersGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 2, 4)
)
ciscoNtpPeersGroupRev1.setObjects(
      *(("CISCO-NTP-MIB", "cntpPeersConfigured"),
        ("CISCO-NTP-MIB", "cntpPeersPeerAddress"),
        ("CISCO-NTP-MIB", "cntpPeersPeerPort"),
        ("CISCO-NTP-MIB", "cntpPeersHostAddress"),
        ("CISCO-NTP-MIB", "cntpPeersHostPort"),
        ("CISCO-NTP-MIB", "cntpPeersLeap"),
        ("CISCO-NTP-MIB", "cntpPeersMode"),
        ("CISCO-NTP-MIB", "cntpPeersStratum"),
        ("CISCO-NTP-MIB", "cntpPeersPeerPoll"),
        ("CISCO-NTP-MIB", "cntpPeersHostPoll"),
        ("CISCO-NTP-MIB", "cntpPeersPrecision"),
        ("CISCO-NTP-MIB", "cntpPeersRootDelay"),
        ("CISCO-NTP-MIB", "cntpPeersRootDispersion"),
        ("CISCO-NTP-MIB", "cntpPeersRefId"),
        ("CISCO-NTP-MIB", "cntpPeersRefTime"),
        ("CISCO-NTP-MIB", "cntpPeersOrgTime"),
        ("CISCO-NTP-MIB", "cntpPeersReceiveTime"),
        ("CISCO-NTP-MIB", "cntpPeersTransmitTime"),
        ("CISCO-NTP-MIB", "cntpPeersUpdateTimeRev1"),
        ("CISCO-NTP-MIB", "cntpPeersReach"),
        ("CISCO-NTP-MIB", "cntpPeersTimer"),
        ("CISCO-NTP-MIB", "cntpPeersOffset"),
        ("CISCO-NTP-MIB", "cntpPeersDelay"),
        ("CISCO-NTP-MIB", "cntpPeersDispersion"),
        ("CISCO-NTP-MIB", "cntpPeersFilterValidEntries"),
        ("CISCO-NTP-MIB", "cntpPeersEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoNtpPeersGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoNtpPeersGroupRev1.setDescription("The NTP peer variables.")

ciscoNtpPeerExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 2, 5)
)
ciscoNtpPeerExtGroup.setObjects(
    ("CISCO-NTP-MIB", "cntpPeersPrefPeer")
)
if mibBuilder.loadTexts:
    ciscoNtpPeerExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNtpPeerExtGroup.setDescription("The extended set of NTP peer variable(s).")

ciscoNtpPeersGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 2, 6)
)
ciscoNtpPeersGroupRev2.setObjects(
      *(("CISCO-NTP-MIB", "cntpPeersConfigured"),
        ("CISCO-NTP-MIB", "cntpPeersPeerAddress"),
        ("CISCO-NTP-MIB", "cntpPeersPeerPort"),
        ("CISCO-NTP-MIB", "cntpPeersHostAddress"),
        ("CISCO-NTP-MIB", "cntpPeersHostPort"),
        ("CISCO-NTP-MIB", "cntpPeersLeap"),
        ("CISCO-NTP-MIB", "cntpPeersMode"),
        ("CISCO-NTP-MIB", "cntpPeersStratum"),
        ("CISCO-NTP-MIB", "cntpPeersPeerPoll"),
        ("CISCO-NTP-MIB", "cntpPeersHostPoll"),
        ("CISCO-NTP-MIB", "cntpPeersPrecision"),
        ("CISCO-NTP-MIB", "cntpPeersRootDelay"),
        ("CISCO-NTP-MIB", "cntpPeersRootDispersion"),
        ("CISCO-NTP-MIB", "cntpPeersRefId"),
        ("CISCO-NTP-MIB", "cntpPeersRefTime"),
        ("CISCO-NTP-MIB", "cntpPeersOrgTime"),
        ("CISCO-NTP-MIB", "cntpPeersReceiveTime"),
        ("CISCO-NTP-MIB", "cntpPeersTransmitTime"),
        ("CISCO-NTP-MIB", "cntpPeersUpdateTimeRev1"),
        ("CISCO-NTP-MIB", "cntpPeersReach"),
        ("CISCO-NTP-MIB", "cntpPeersTimer"),
        ("CISCO-NTP-MIB", "cntpPeersOffset"),
        ("CISCO-NTP-MIB", "cntpPeersDelay"),
        ("CISCO-NTP-MIB", "cntpPeersDispersion"),
        ("CISCO-NTP-MIB", "cntpPeersFilterValidEntries"),
        ("CISCO-NTP-MIB", "cntpPeersEntryStatus"),
        ("CISCO-NTP-MIB", "cntpPeersPeerName"),
        ("CISCO-NTP-MIB", "cntpPeersPeerType"))
)
if mibBuilder.loadTexts:
    ciscoNtpPeersGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNtpPeersGroupRev2.setDescription("The NTP peer variables.")

ciscoNtpSysExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 2, 7)
)
ciscoNtpSysExtGroup.setObjects(
    ("CISCO-NTP-MIB", "cntpSysSrvStatus")
)
if mibBuilder.loadTexts:
    ciscoNtpSysExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNtpSysExtGroup.setDescription("The extended set of NTP system variable(s).")


# Notification objects

ciscoNtpSrvStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 0, 1)
)
ciscoNtpSrvStatusChange.setObjects(
    ("CISCO-NTP-MIB", "cntpSysSrvStatus")
)
if mibBuilder.loadTexts:
    ciscoNtpSrvStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNtpSrvStatusChange.setDescription("This notification is generated whenever the value of cntpSysSrvStatus changes.")

ciscoNtpHighPriorityConnFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 0, 2)
)
ciscoNtpHighPriorityConnFailure.setObjects(
    ("CISCO-NTP-MIB", "cntpPeersPeerAddress")
)
if mibBuilder.loadTexts:
    ciscoNtpHighPriorityConnFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNtpHighPriorityConnFailure.setDescription("A failure to connect with an high priority NTP server (e.g. a server at the lowest stratum) is detected.")

ciscoNtpHighPriorityConnRestore = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 0, 3)
)
ciscoNtpHighPriorityConnRestore.setObjects(
    ("CISCO-NTP-MIB", "cntpPeersPeerAddress")
)
if mibBuilder.loadTexts:
    ciscoNtpHighPriorityConnRestore.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNtpHighPriorityConnRestore.setDescription("A connection with an high priority NTP server (e.g. a server at the lowest stratum) is restored.")

ciscoNtpGeneralConnFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 0, 4)
)
if mibBuilder.loadTexts:
    ciscoNtpGeneralConnFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNtpGeneralConnFailure.setDescription("This trap is sent when the device loses connectivity to all NTP servers.")

ciscoNtpGeneralConnRestore = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 0, 5)
)
ciscoNtpGeneralConnRestore.setObjects(
    ("CISCO-NTP-MIB", "cntpPeersPeerAddress")
)
if mibBuilder.loadTexts:
    ciscoNtpGeneralConnRestore.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNtpGeneralConnRestore.setDescription("This trap is sent when the connection with at least one NTP server has been restored (e.g. after a ciscoNtpGeneralConnFailure).")


# Notifications groups

ciscoNtpSrvNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 2, 8)
)
ciscoNtpSrvNotifGroup.setObjects(
      *(("CISCO-NTP-MIB", "ciscoNtpSrvStatusChange"),
        ("CISCO-NTP-MIB", "ciscoNtpHighPriorityConnFailure"),
        ("CISCO-NTP-MIB", "ciscoNtpHighPriorityConnRestore"),
        ("CISCO-NTP-MIB", "ciscoNtpGeneralConnFailure"),
        ("CISCO-NTP-MIB", "ciscoNtpGeneralConnRestore"))
)
if mibBuilder.loadTexts:
    ciscoNtpSrvNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNtpSrvNotifGroup.setDescription("The collection of notifications for the NTP Server.")


# Agent capabilities


# Module compliance

ciscoNtpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 1, 1)
)
ciscoNtpMIBCompliance.setObjects(
      *(("CISCO-NTP-MIB", "ciscoNtpSysGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpPeersGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpFilterGroup"))
)
if mibBuilder.loadTexts:
    ciscoNtpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNtpMIBCompliance.setDescription("The compliance statement for Cisco agents which implement the Cisco NTP MIB.")

ciscoNtpMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 1, 2)
)
ciscoNtpMIBComplianceRev1.setObjects(
      *(("CISCO-NTP-MIB", "ciscoNtpSysGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpPeersGroupRev1"),
        ("CISCO-NTP-MIB", "ciscoNtpFilterGroup"))
)
if mibBuilder.loadTexts:
    ciscoNtpMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNtpMIBComplianceRev1.setDescription("The compliance statement for Cisco agents which implement the Cisco NTP MIB.")

ciscoNtpMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 1, 3)
)
ciscoNtpMIBComplianceRev2.setObjects(
      *(("CISCO-NTP-MIB", "ciscoNtpSysGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpPeersGroupRev1"),
        ("CISCO-NTP-MIB", "ciscoNtpFilterGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpPeerExtGroup"))
)
if mibBuilder.loadTexts:
    ciscoNtpMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNtpMIBComplianceRev2.setDescription("The compliance statement for Cisco agents which implement the Cisco NTP MIB.")

ciscoNtpMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 1, 4)
)
ciscoNtpMIBComplianceRev3.setObjects(
      *(("CISCO-NTP-MIB", "ciscoNtpSysGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpPeersGroupRev2"),
        ("CISCO-NTP-MIB", "ciscoNtpFilterGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpPeerExtGroup"))
)
if mibBuilder.loadTexts:
    ciscoNtpMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoNtpMIBComplianceRev3.setDescription("The compliance statement for Cisco agents which implement the Cisco NTP MIB.")

ciscoNtpMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 168, 2, 1, 5)
)
ciscoNtpMIBComplianceRev4.setObjects(
      *(("CISCO-NTP-MIB", "ciscoNtpSysGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpPeersGroupRev2"),
        ("CISCO-NTP-MIB", "ciscoNtpFilterGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpPeerExtGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpSysExtGroup"),
        ("CISCO-NTP-MIB", "ciscoNtpSrvNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoNtpMIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNtpMIBComplianceRev4.setDescription("The compliance statement for Cisco agents which implement the Cisco NTP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NTP-MIB",
    **{"NTPTimeStamp": NTPTimeStamp,
       "NTPLeapIndicator": NTPLeapIndicator,
       "NTPSignedTimeValue": NTPSignedTimeValue,
       "NTPUnsignedTimeValue": NTPUnsignedTimeValue,
       "NTPStratum": NTPStratum,
       "NTPRefId": NTPRefId,
       "NTPPollInterval": NTPPollInterval,
       "NTPAssocIdentifier": NTPAssocIdentifier,
       "ciscoNtpMIB": ciscoNtpMIB,
       "ciscoNtpMIBNotifs": ciscoNtpMIBNotifs,
       "ciscoNtpSrvStatusChange": ciscoNtpSrvStatusChange,
       "ciscoNtpHighPriorityConnFailure": ciscoNtpHighPriorityConnFailure,
       "ciscoNtpHighPriorityConnRestore": ciscoNtpHighPriorityConnRestore,
       "ciscoNtpGeneralConnFailure": ciscoNtpGeneralConnFailure,
       "ciscoNtpGeneralConnRestore": ciscoNtpGeneralConnRestore,
       "ciscoNtpMIBObjects": ciscoNtpMIBObjects,
       "cntpSystem": cntpSystem,
       "cntpSysLeap": cntpSysLeap,
       "cntpSysStratum": cntpSysStratum,
       "cntpSysPrecision": cntpSysPrecision,
       "cntpSysRootDelay": cntpSysRootDelay,
       "cntpSysRootDispersion": cntpSysRootDispersion,
       "cntpSysRefId": cntpSysRefId,
       "cntpSysRefTime": cntpSysRefTime,
       "cntpSysPoll": cntpSysPoll,
       "cntpSysPeer": cntpSysPeer,
       "cntpSysClock": cntpSysClock,
       "cntpSysSrvStatus": cntpSysSrvStatus,
       "cntpPeers": cntpPeers,
       "cntpPeersVarTable": cntpPeersVarTable,
       "cntpPeersVarEntry": cntpPeersVarEntry,
       "cntpPeersAssocId": cntpPeersAssocId,
       "cntpPeersConfigured": cntpPeersConfigured,
       "cntpPeersPeerAddress": cntpPeersPeerAddress,
       "cntpPeersPeerPort": cntpPeersPeerPort,
       "cntpPeersHostAddress": cntpPeersHostAddress,
       "cntpPeersHostPort": cntpPeersHostPort,
       "cntpPeersLeap": cntpPeersLeap,
       "cntpPeersMode": cntpPeersMode,
       "cntpPeersStratum": cntpPeersStratum,
       "cntpPeersPeerPoll": cntpPeersPeerPoll,
       "cntpPeersHostPoll": cntpPeersHostPoll,
       "cntpPeersPrecision": cntpPeersPrecision,
       "cntpPeersRootDelay": cntpPeersRootDelay,
       "cntpPeersRootDispersion": cntpPeersRootDispersion,
       "cntpPeersRefId": cntpPeersRefId,
       "cntpPeersRefTime": cntpPeersRefTime,
       "cntpPeersOrgTime": cntpPeersOrgTime,
       "cntpPeersReceiveTime": cntpPeersReceiveTime,
       "cntpPeersTransmitTime": cntpPeersTransmitTime,
       "cntpPeersUpdateTime": cntpPeersUpdateTime,
       "cntpPeersReach": cntpPeersReach,
       "cntpPeersTimer": cntpPeersTimer,
       "cntpPeersOffset": cntpPeersOffset,
       "cntpPeersDelay": cntpPeersDelay,
       "cntpPeersDispersion": cntpPeersDispersion,
       "cntpPeersFilterValidEntries": cntpPeersFilterValidEntries,
       "cntpPeersEntryStatus": cntpPeersEntryStatus,
       "cntpPeersUpdateTimeRev1": cntpPeersUpdateTimeRev1,
       "cntpPeersPrefPeer": cntpPeersPrefPeer,
       "cntpPeersPeerType": cntpPeersPeerType,
       "cntpPeersPeerName": cntpPeersPeerName,
       "cntpFilter": cntpFilter,
       "cntpFilterRegisterTable": cntpFilterRegisterTable,
       "cntpFilterRegisterEntry": cntpFilterRegisterEntry,
       "cntpFilterIndex": cntpFilterIndex,
       "cntpFilterPeersOffset": cntpFilterPeersOffset,
       "cntpFilterPeersDelay": cntpFilterPeersDelay,
       "cntpFilterPeersDispersion": cntpFilterPeersDispersion,
       "ciscoNtpMIBConformance": ciscoNtpMIBConformance,
       "ciscoNtpMIBCompliances": ciscoNtpMIBCompliances,
       "ciscoNtpMIBCompliance": ciscoNtpMIBCompliance,
       "ciscoNtpMIBComplianceRev1": ciscoNtpMIBComplianceRev1,
       "ciscoNtpMIBComplianceRev2": ciscoNtpMIBComplianceRev2,
       "ciscoNtpMIBComplianceRev3": ciscoNtpMIBComplianceRev3,
       "ciscoNtpMIBComplianceRev4": ciscoNtpMIBComplianceRev4,
       "ciscoNtpMIBGroups": ciscoNtpMIBGroups,
       "ciscoNtpSysGroup": ciscoNtpSysGroup,
       "ciscoNtpPeersGroup": ciscoNtpPeersGroup,
       "ciscoNtpFilterGroup": ciscoNtpFilterGroup,
       "ciscoNtpPeersGroupRev1": ciscoNtpPeersGroupRev1,
       "ciscoNtpPeerExtGroup": ciscoNtpPeerExtGroup,
       "ciscoNtpPeersGroupRev2": ciscoNtpPeersGroupRev2,
       "ciscoNtpSysExtGroup": ciscoNtpSysExtGroup,
       "ciscoNtpSrvNotifGroup": ciscoNtpSrvNotifGroup}
)
