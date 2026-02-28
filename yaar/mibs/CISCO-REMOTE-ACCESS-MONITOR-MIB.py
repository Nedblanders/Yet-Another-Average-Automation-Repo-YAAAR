# SNMP MIB module (CISCO-REMOTE-ACCESS-MONITOR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-REMOTE-ACCESS-MONITOR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:59:49 2026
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
 iso,
 zeroDotZero) = mibBuilder.importSymbols(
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
    "iso",
    "zeroDotZero")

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

ciscoRemoteAccessMonitorMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392)
)
if mibBuilder.loadTexts:
    ciscoRemoteAccessMonitorMIB.setRevisions(
        ("2020-10-04 00:00",
         "2008-08-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRemoteAccessMonitorMIB.setLastUpdated("202010040000Z")
if mibBuilder.loadTexts:
    ciscoRemoteAccessMonitorMIB.setOrganization("Cisco Systems")
if mibBuilder.loadTexts:
    ciscoRemoteAccessMonitorMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoRemoteAccessMonitorMIB.setDescription("Acronyms and Definitions The following acronyms and terms are used in this document: IPSec: Secure IP Protocol VPN: Virtual Private Network RAS: Remote Access Service ISP: Internet Service Provider. LAN: Local Area Network Group: A collection of remote access users grouped and managed together as a single entity for administrative convenience. Session: A Remote Access Session. SVC: SSL VPN Client Webvpn: VPN connection established using web browser. Overview of the MIB This is a MIB Module for monitoring the structures in Virtual Private Networks based remote access networks. The MIB seeks to create a common model of Remote Access across implementations of the service on layer 2 (PPTP, L2TP, L2F), layer 3 (IPsec) and layer 4 (SSL) virtual private networks. The MIB defines counters and objects of interest to performance/fault monitoring in a way which is independent of the technology of the remote access implementation. MIB contains eight major groups of objects which are used to manage Remote Access connections: a) Remote Access capacity group This section defines metrics to gauge the limits of resources on this device which are critical to RAS service. b) Remote Access resource usage group This section defines metrics to gauge the usage of resources on this device which are critical to RAS service service. c) Current activity and performance of RAS service This section defines metrics to gauge the current remote access activity. d) Remote Access Service failures This section defines metrics to monitor session failures and failures of the service itself, measured at aggregate level, session level and group level. e) Security violations in the Remote Access service This section defines metrics which reflect the state of remote access service of interest to Security Operations staff in an enterprise. f) Threshold group (allows definition of high water marks) This section allows the management entity to define thresholds to set high water marks on critical metrics. g) Notifications This section defines notifications to signal significant events pertaining to the Remote Access Service.")


# Types definitions


# TEXTUAL-CONVENTIONS



class RasProtocol(TextualConvention, Integer32):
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
        *(("other", 1),
          ("ipsec", 2),
          ("l2tp", 3),
          ("l2tpoveripsec", 4),
          ("pptp", 5),
          ("l2f", 6),
          ("ssl", 7))
    )

    if mibBuilder.loadTexts:
        description = "The protocol immediately underlying the remote access session. The value 'other' has been listed to allow for the MIB to be supported on proprietary protocols not listed here."


class UserAuthenMethod(TextualConvention, Integer32):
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
        *(("none", 1),
          ("other", 2),
          ("radius", 3),
          ("tacacsplus", 4),
          ("kerberos", 5),
          ("local", 6),
          ("ldap", 7),
          ("ntlm", 8),
          ("sdi", 9))
    )

    if mibBuilder.loadTexts:
        description = "The mechanism used to authenticate the user. The value 'other' has been listed to allow for the MIB to support proprietary authentication methods not listed here."


class UserAuthorMethod(TextualConvention, Integer32):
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
        *(("none", 1),
          ("other", 2),
          ("radius", 3),
          ("tacacsplus", 4),
          ("kerberos", 5),
          ("local", 6),
          ("ldap", 7))
    )

    if mibBuilder.loadTexts:
        description = "The mechanism used to authorize the user. The value 'other' has been listed to allow for the MIB to support proprietary authorization mechanisms not listed here."


class SessionEncrAlgo(TextualConvention, Integer32):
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
        *(("none", 1),
          ("des", 2),
          ("des3", 3),
          ("rc4", 4),
          ("rc5", 5),
          ("idea", 6),
          ("cast", 7),
          ("blowfish", 8),
          ("aes", 9))
    )

    if mibBuilder.loadTexts:
        description = "The encryption algorithm used to secure the remote access session."


class SessionAuthAlgo(TextualConvention, Integer32):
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
        *(("none", 1),
          ("other", 2),
          ("hmacMd5", 3),
          ("hmacSha", 4))
    )

    if mibBuilder.loadTexts:
        description = "The authentication algorithm used by to perform packet authentication in the remote access session. The value 'other' has been listed to allow for the MIB to support packet validation algorithms not listed here."


class SessionCompressionAlgo(TextualConvention, Integer32):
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
        *(("none", 1),
          ("other", 2),
          ("lzs", 3))
    )

    if mibBuilder.loadTexts:
        description = "The compression algorithm used in the remote access session. The value 'other' has been listed to allow for the MIB to support compression not listed here."


class SessionStatus(TextualConvention, Integer32):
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
        *(("initializing", 1),
          ("established", 2),
          ("terminating", 3))
    )

    if mibBuilder.loadTexts:
        description = "The status of a remote access session. initializing: the session is in the process of being established established : the session is established and is ready to carry application traffic. Sessions in this state may also be referred to as 'active' sessions. terminating : the session is in the process of termination. Objects of this type may be used to terminate an established session by setting value of the object to terminating(3). Management entity may not write values initializing(1) or established(2) onto objects of this type. Doing so would cause the managed entity to return an error condition."


class SessionIndex(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The type used to index a remote access session."


class FailureRecordIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "The type used to index failure records in the failure archive."


# MIB Managed Objects in the order of their OIDs

_CiscoRasMonitorMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoRasMonitorMIBNotifs = _CiscoRasMonitorMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 0)
)
_CiscoRasMonitorMIBObjects_ObjectIdentity = ObjectIdentity
ciscoRasMonitorMIBObjects = _CiscoRasMonitorMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1)
)
_CrasCapacity_ObjectIdentity = ObjectIdentity
crasCapacity = _CrasCapacity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 1)
)


class _CrasMaxSessionsSupportable_Type(Integer32):
    """Custom type crasMaxSessionsSupportable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CrasMaxSessionsSupportable_Type.__name__ = "Integer32"
_CrasMaxSessionsSupportable_Object = MibScalar
crasMaxSessionsSupportable = _CrasMaxSessionsSupportable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 1, 1),
    _CrasMaxSessionsSupportable_Type()
)
crasMaxSessionsSupportable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasMaxSessionsSupportable.setStatus("current")
if mibBuilder.loadTexts:
    crasMaxSessionsSupportable.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasMaxSessionsSupportable.setDescription("The maximum number of remote access sessions that may be supported on this device. If the device imposes no arbitrary limit on the maximum number of sessions, it should return a value of 0.")


class _CrasMaxUsersSupportable_Type(Integer32):
    """Custom type crasMaxUsersSupportable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CrasMaxUsersSupportable_Type.__name__ = "Integer32"
_CrasMaxUsersSupportable_Object = MibScalar
crasMaxUsersSupportable = _CrasMaxUsersSupportable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 1, 2),
    _CrasMaxUsersSupportable_Type()
)
crasMaxUsersSupportable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasMaxUsersSupportable.setStatus("current")
if mibBuilder.loadTexts:
    crasMaxUsersSupportable.setUnits("Users")
if mibBuilder.loadTexts:
    crasMaxUsersSupportable.setDescription("The maximum number of remote access users for whom Remote Access sessions may be supported on this device. If the device imposes no arbitrary limit on the maximum number of users, it should return a value of 0.")


class _CrasMaxGroupsSupportable_Type(Integer32):
    """Custom type crasMaxGroupsSupportable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CrasMaxGroupsSupportable_Type.__name__ = "Integer32"
_CrasMaxGroupsSupportable_Object = MibScalar
crasMaxGroupsSupportable = _CrasMaxGroupsSupportable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 1, 3),
    _CrasMaxGroupsSupportable_Type()
)
crasMaxGroupsSupportable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasMaxGroupsSupportable.setStatus("current")
if mibBuilder.loadTexts:
    crasMaxGroupsSupportable.setUnits("Groups")
if mibBuilder.loadTexts:
    crasMaxGroupsSupportable.setDescription("The maximum number of remote access groups that may be defined on this device. 'Group' refers to a collection of users grouped together for administrative convenience. If the device imposes no arbitrary limit on the maximum number of groups, it should return a value of 0.")


class _CrasNumCryptoAccelerators_Type(Integer32):
    """Custom type crasNumCryptoAccelerators based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CrasNumCryptoAccelerators_Type.__name__ = "Integer32"
_CrasNumCryptoAccelerators_Object = MibScalar
crasNumCryptoAccelerators = _CrasNumCryptoAccelerators_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 1, 4),
    _CrasNumCryptoAccelerators_Type()
)
crasNumCryptoAccelerators.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumCryptoAccelerators.setStatus("current")
if mibBuilder.loadTexts:
    crasNumCryptoAccelerators.setUnits("Users")
if mibBuilder.loadTexts:
    crasNumCryptoAccelerators.setDescription("The maximum number of hardware crypto accelerators which can be installed on this device to support remote access sessions. 'cryptoaccelerator' denotes a hardware/software entity which the managed entity uses to offload some or all computations pertaining to cryptographic operations. If the device imposes no arbitrary limit on the number of crypto accelerators to support Remote Access function, it should return a value of 0.")
_CrasResourceUsage_ObjectIdentity = ObjectIdentity
crasResourceUsage = _CrasResourceUsage_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 2)
)
_CrasGlobalBwUsage_Type = Gauge32
_CrasGlobalBwUsage_Object = MibScalar
crasGlobalBwUsage = _CrasGlobalBwUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 2, 1),
    _CrasGlobalBwUsage_Type()
)
crasGlobalBwUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGlobalBwUsage.setStatus("current")
if mibBuilder.loadTexts:
    crasGlobalBwUsage.setUnits("MBytes/second")
if mibBuilder.loadTexts:
    crasGlobalBwUsage.setDescription("The average bandwidth used by all the active remote access sessions.")
_CrasActivity_ObjectIdentity = ObjectIdentity
crasActivity = _CrasActivity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3)
)
_CrasNumSessions_Type = Gauge32
_CrasNumSessions_Object = MibScalar
crasNumSessions = _CrasNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 1),
    _CrasNumSessions_Type()
)
crasNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasNumSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasNumSessions.setDescription("The number of currently active sessions. A session is a connection terminating on the managed entity which has been established to provide remote access connectivity to a user. A session is said to be 'active' if it is ready to carry application traffic between the user and the managed entity. A session which is not active is defined to be 'dormant'.")
_CrasNumPrevSessions_Type = Counter32
_CrasNumPrevSessions_Object = MibScalar
crasNumPrevSessions = _CrasNumPrevSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 2),
    _CrasNumPrevSessions_Type()
)
crasNumPrevSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumPrevSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasNumPrevSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasNumPrevSessions.setDescription("The number of remote access sessions which were previously active but which where since terminated. Measured since the last reboot of the device.")
_CrasNumUsers_Type = Gauge32
_CrasNumUsers_Object = MibScalar
crasNumUsers = _CrasNumUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 3),
    _CrasNumUsers_Type()
)
crasNumUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumUsers.setStatus("current")
if mibBuilder.loadTexts:
    crasNumUsers.setUnits("Users")
if mibBuilder.loadTexts:
    crasNumUsers.setDescription("The number of users who have active sessions.")
_CrasNumGroups_Type = Gauge32
_CrasNumGroups_Object = MibScalar
crasNumGroups = _CrasNumGroups_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 4),
    _CrasNumGroups_Type()
)
crasNumGroups.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumGroups.setStatus("current")
if mibBuilder.loadTexts:
    crasNumGroups.setUnits("Groups")
if mibBuilder.loadTexts:
    crasNumGroups.setDescription("The number of user groups whose members have active sessions.")
_CrasGlobalInPkts_Type = Counter64
_CrasGlobalInPkts_Object = MibScalar
crasGlobalInPkts = _CrasGlobalInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 5),
    _CrasGlobalInPkts_Type()
)
crasGlobalInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGlobalInPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasGlobalInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasGlobalInPkts.setDescription("The total number of packets received by all currently and previously active remote access sessions.")
_CrasGlobalOutPkts_Type = Counter64
_CrasGlobalOutPkts_Object = MibScalar
crasGlobalOutPkts = _CrasGlobalOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 6),
    _CrasGlobalOutPkts_Type()
)
crasGlobalOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGlobalOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasGlobalOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasGlobalOutPkts.setDescription("The total number of packets transmitted by all currently and previously active remote access sessions.")
_CrasGlobalInOctets_Type = Counter64
_CrasGlobalInOctets_Object = MibScalar
crasGlobalInOctets = _CrasGlobalInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 7),
    _CrasGlobalInOctets_Type()
)
crasGlobalInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGlobalInOctets.setStatus("current")
if mibBuilder.loadTexts:
    crasGlobalInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    crasGlobalInOctets.setDescription("The total number of octets received by all currently and previously active remote access sessions. This value is accumulated BEFORE determining whether or not the packet should be decompressed.")
_CrasGlobalInDecompOctets_Type = Counter64
_CrasGlobalInDecompOctets_Object = MibScalar
crasGlobalInDecompOctets = _CrasGlobalInDecompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 8),
    _CrasGlobalInDecompOctets_Type()
)
crasGlobalInDecompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGlobalInDecompOctets.setStatus("current")
if mibBuilder.loadTexts:
    crasGlobalInDecompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    crasGlobalInDecompOctets.setDescription("The total number of decompressed octets received by all current and previous remote access sessions. This value is accumulated AFTER the packet is decompressed. If compression is not being used, this value will match the value of crasGlobalInOctets.")
_CrasGlobalOutOctets_Type = Counter64
_CrasGlobalOutOctets_Object = MibScalar
crasGlobalOutOctets = _CrasGlobalOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 9),
    _CrasGlobalOutOctets_Type()
)
crasGlobalOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGlobalOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    crasGlobalOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    crasGlobalOutOctets.setDescription("The total number of octets transmitted by all currently and previously active remote access sessions. This value is accumulated AFTER determining whether or not the packet should be compressed.")
_CrasGlobalOutUncompOctets_Type = Counter64
_CrasGlobalOutUncompOctets_Object = MibScalar
crasGlobalOutUncompOctets = _CrasGlobalOutUncompOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 10),
    _CrasGlobalOutUncompOctets_Type()
)
crasGlobalOutUncompOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGlobalOutUncompOctets.setStatus("current")
if mibBuilder.loadTexts:
    crasGlobalOutUncompOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    crasGlobalOutUncompOctets.setDescription("The total number of uncompressed octets sent by all current and previous remote access sessions. This value is accumulated BEFORE the packet is compressed. If compression is not being used, this value will match the value of crasGlobalOutOctets.")
_CrasGlobalInDropPkts_Type = Counter64
_CrasGlobalInDropPkts_Object = MibScalar
crasGlobalInDropPkts = _CrasGlobalInDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 11),
    _CrasGlobalInDropPkts_Type()
)
crasGlobalInDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGlobalInDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasGlobalInDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasGlobalInDropPkts.setDescription("The total number of packets which were dropped during receive processing by all currently and previously active remote access sessions.")
_CrasGlobalOutDropPkts_Type = Counter64
_CrasGlobalOutDropPkts_Object = MibScalar
crasGlobalOutDropPkts = _CrasGlobalOutDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 12),
    _CrasGlobalOutDropPkts_Type()
)
crasGlobalOutDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGlobalOutDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasGlobalOutDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasGlobalOutDropPkts.setDescription("The total number of packets which were dropped during receive processing by all currently and previously active remote access sessions.")
_CrasSessionTable_Object = MibTable
crasSessionTable = _CrasSessionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21)
)
if mibBuilder.loadTexts:
    crasSessionTable.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionTable.setDescription("This table lists all the currently active sessions. For each session, it lists the attributes (user, group, protocol, security), statistics (packet and octets) and status.")
_CrasSessionEntry_Object = MibTableRow
crasSessionEntry = _CrasSessionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1)
)
crasSessionEntry.setIndexNames(
    (0, "CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasUsername"),
    (0, "CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionIndex"),
)
if mibBuilder.loadTexts:
    crasSessionEntry.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionEntry.setDescription("Each entry contains the attributes, statistics and status of an active session.")


class _CrasUsername_Type(SnmpAdminString):
    """Custom type crasUsername based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CrasUsername_Type.__name__ = "SnmpAdminString"
_CrasUsername_Object = MibTableColumn
crasUsername = _CrasUsername_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 1),
    _CrasUsername_Type()
)
crasUsername.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crasUsername.setStatus("current")
if mibBuilder.loadTexts:
    crasUsername.setDescription("The name of the user associated with this remote access session.")
_CrasGroup_Type = SnmpAdminString
_CrasGroup_Object = MibTableColumn
crasGroup = _CrasGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 2),
    _CrasGroup_Type()
)
crasGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGroup.setStatus("current")
if mibBuilder.loadTexts:
    crasGroup.setDescription("The name of the user group to which this remote access session belongs.")
_CrasSessionIndex_Type = SessionIndex
_CrasSessionIndex_Object = MibTableColumn
crasSessionIndex = _CrasSessionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 3),
    _CrasSessionIndex_Type()
)
crasSessionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crasSessionIndex.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionIndex.setDescription("Unique index to distinguish between multiple Remote Access Sessions associated with the same user. The value of crasSessionIndex must increase monotonically till it wraps. An implementation may choose to wrap this index before the value of 2147483647.")
_CrasAuthenMethod_Type = UserAuthenMethod
_CrasAuthenMethod_Object = MibTableColumn
crasAuthenMethod = _CrasAuthenMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 4),
    _CrasAuthenMethod_Type()
)
crasAuthenMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasAuthenMethod.setStatus("current")
if mibBuilder.loadTexts:
    crasAuthenMethod.setDescription("The method used to authenticate the user prior to establishing the session.")
_CrasAuthorMethod_Type = UserAuthorMethod
_CrasAuthorMethod_Object = MibTableColumn
crasAuthorMethod = _CrasAuthorMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 5),
    _CrasAuthorMethod_Type()
)
crasAuthorMethod.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasAuthorMethod.setStatus("current")
if mibBuilder.loadTexts:
    crasAuthorMethod.setDescription("The method used to authorize the user prior to establishing the session.")
_CrasSessionDuration_Type = Counter32
_CrasSessionDuration_Object = MibTableColumn
crasSessionDuration = _CrasSessionDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 6),
    _CrasSessionDuration_Type()
)
crasSessionDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionDuration.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionDuration.setDescription("The number of seconds elapsed since this session was established.")
_CrasLocalAddressType_Type = InetAddressType
_CrasLocalAddressType_Object = MibTableColumn
crasLocalAddressType = _CrasLocalAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 7),
    _CrasLocalAddressType_Type()
)
crasLocalAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasLocalAddressType.setStatus("current")
if mibBuilder.loadTexts:
    crasLocalAddressType.setDescription("The type of the address returned in 'crasLocalAddress'.")
_CrasLocalAddress_Type = InetAddress
_CrasLocalAddress_Object = MibTableColumn
crasLocalAddress = _CrasLocalAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 8),
    _CrasLocalAddress_Type()
)
crasLocalAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasLocalAddress.setStatus("current")
if mibBuilder.loadTexts:
    crasLocalAddress.setDescription("The IP address assigned to the client of this session in the private network assigned by the managed entity.")
_CrasISPAddressType_Type = InetAddressType
_CrasISPAddressType_Object = MibTableColumn
crasISPAddressType = _CrasISPAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 9),
    _CrasISPAddressType_Type()
)
crasISPAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasISPAddressType.setStatus("current")
if mibBuilder.loadTexts:
    crasISPAddressType.setDescription("The type of the address returned in 'crasISPAddress'.")
_CrasISPAddress_Type = InetAddress
_CrasISPAddress_Object = MibTableColumn
crasISPAddress = _CrasISPAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 10),
    _CrasISPAddress_Type()
)
crasISPAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasISPAddress.setStatus("current")
if mibBuilder.loadTexts:
    crasISPAddress.setDescription("The IP address of the peer (client) assigned by the ISP. This is the address of the client device in the public network.")
_CrasSessionProtocol_Type = RasProtocol
_CrasSessionProtocol_Object = MibTableColumn
crasSessionProtocol = _CrasSessionProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 11),
    _CrasSessionProtocol_Type()
)
crasSessionProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionProtocol.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionProtocol.setDescription("The protocol underlying this remote access session.")


class _CrasProtocolElement_Type(ObjectIdentifier):
    """Custom type crasProtocolElement based on ObjectIdentifier"""
    defaultValue = (0, 0)


_CrasProtocolElement_Type.__name__ = "ObjectIdentifier"
_CrasProtocolElement_Object = MibTableColumn
crasProtocolElement = _CrasProtocolElement_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 12),
    _CrasProtocolElement_Type()
)
crasProtocolElement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasProtocolElement.setStatus("current")
if mibBuilder.loadTexts:
    crasProtocolElement.setDescription("A reference to MIB definitions specific to the protocol underlying corresponding to the session or tunnel used to realized the remote access session corresponding to this conceptual row. For instance, if this remote access session is based on IPsec, then this object must contain the complete instance identifier of the IPsec tunnel corresponding to this remote access session. If no MIB definitions specific to the underlying protocol are available, the value should be set to the OBJECT IDENTIFIER { 0 0 }.")
_CrasSessionEncryptionAlgo_Type = SessionEncrAlgo
_CrasSessionEncryptionAlgo_Object = MibTableColumn
crasSessionEncryptionAlgo = _CrasSessionEncryptionAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 13),
    _CrasSessionEncryptionAlgo_Type()
)
crasSessionEncryptionAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionEncryptionAlgo.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionEncryptionAlgo.setDescription("The algorithm used by this remote access session to encrypt its payload.")
_CrasSessionPktAuthenAlgo_Type = SessionAuthAlgo
_CrasSessionPktAuthenAlgo_Object = MibTableColumn
crasSessionPktAuthenAlgo = _CrasSessionPktAuthenAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 14),
    _CrasSessionPktAuthenAlgo_Type()
)
crasSessionPktAuthenAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionPktAuthenAlgo.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionPktAuthenAlgo.setDescription("The algorithm used by this remote access session to to validate packets.")
_CrasSessionCompressionAlgo_Type = SessionCompressionAlgo
_CrasSessionCompressionAlgo_Object = MibTableColumn
crasSessionCompressionAlgo = _CrasSessionCompressionAlgo_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 15),
    _CrasSessionCompressionAlgo_Type()
)
crasSessionCompressionAlgo.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionCompressionAlgo.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionCompressionAlgo.setDescription("The algorithm used by this remote access session to compress packets.")


class _CrasHeartbeatInterval_Type(Unsigned32):
    """Custom type crasHeartbeatInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CrasHeartbeatInterval_Type.__name__ = "Unsigned32"
_CrasHeartbeatInterval_Object = MibTableColumn
crasHeartbeatInterval = _CrasHeartbeatInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 16),
    _CrasHeartbeatInterval_Type()
)
crasHeartbeatInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasHeartbeatInterval.setStatus("current")
if mibBuilder.loadTexts:
    crasHeartbeatInterval.setUnits("Seconds")
if mibBuilder.loadTexts:
    crasHeartbeatInterval.setDescription("The interval in seconds between two successive heartbeats employed by this session. Value of 0 denotes that no heartbeat is used.")
_CrasClientVendorString_Type = SnmpAdminString
_CrasClientVendorString_Object = MibTableColumn
crasClientVendorString = _CrasClientVendorString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 17),
    _CrasClientVendorString_Type()
)
crasClientVendorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasClientVendorString.setStatus("current")
if mibBuilder.loadTexts:
    crasClientVendorString.setDescription("The string identifying the vendor of the client application initiating this Remote Access session.")
_CrasClientVersionString_Type = SnmpAdminString
_CrasClientVersionString_Object = MibTableColumn
crasClientVersionString = _CrasClientVersionString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 18),
    _CrasClientVersionString_Type()
)
crasClientVersionString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasClientVersionString.setStatus("current")
if mibBuilder.loadTexts:
    crasClientVersionString.setDescription("The string identifying the version of the of the client application initiating the Remote Access session. This can be used by the administrator to identify which users are running unsupported client versions.")
_CrasClientOSVendorString_Type = SnmpAdminString
_CrasClientOSVendorString_Object = MibTableColumn
crasClientOSVendorString = _CrasClientOSVendorString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 19),
    _CrasClientOSVendorString_Type()
)
crasClientOSVendorString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasClientOSVendorString.setStatus("current")
if mibBuilder.loadTexts:
    crasClientOSVendorString.setDescription("The string identifying the vendor of the operating system on which the client application initiating the Remote Access Session is running.")
_CrasClientOSVersionString_Type = SnmpAdminString
_CrasClientOSVersionString_Object = MibTableColumn
crasClientOSVersionString = _CrasClientOSVersionString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 20),
    _CrasClientOSVersionString_Type()
)
crasClientOSVersionString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasClientOSVersionString.setStatus("current")
if mibBuilder.loadTexts:
    crasClientOSVersionString.setDescription("The string identifying the version of the operating system of the entity which initiated this Remote Access session.")
_CrasPrimWINSServerAddrType_Type = InetAddressType
_CrasPrimWINSServerAddrType_Object = MibTableColumn
crasPrimWINSServerAddrType = _CrasPrimWINSServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 21),
    _CrasPrimWINSServerAddrType_Type()
)
crasPrimWINSServerAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasPrimWINSServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    crasPrimWINSServerAddrType.setDescription("The type of the address returned in 'crasPrimWINSServer'.")
_CrasPrimWINSServer_Type = InetAddress
_CrasPrimWINSServer_Object = MibTableColumn
crasPrimWINSServer = _CrasPrimWINSServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 22),
    _CrasPrimWINSServer_Type()
)
crasPrimWINSServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasPrimWINSServer.setStatus("current")
if mibBuilder.loadTexts:
    crasPrimWINSServer.setDescription("The IP address of the primary WINS server assigned managed entity to this client session.")
_CrasSecWINSServerAddrType_Type = InetAddressType
_CrasSecWINSServerAddrType_Object = MibTableColumn
crasSecWINSServerAddrType = _CrasSecWINSServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 23),
    _CrasSecWINSServerAddrType_Type()
)
crasSecWINSServerAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSecWINSServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    crasSecWINSServerAddrType.setDescription("The type of the address returned in 'crasSecWINSServer'.")
_CrasSecWINSServer_Type = InetAddress
_CrasSecWINSServer_Object = MibTableColumn
crasSecWINSServer = _CrasSecWINSServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 24),
    _CrasSecWINSServer_Type()
)
crasSecWINSServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSecWINSServer.setStatus("current")
if mibBuilder.loadTexts:
    crasSecWINSServer.setDescription("The IP address of the secondary WINS server assigned by the managed entity to this client session.")
_CrasPrimDNSServerAddrType_Type = InetAddressType
_CrasPrimDNSServerAddrType_Object = MibTableColumn
crasPrimDNSServerAddrType = _CrasPrimDNSServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 25),
    _CrasPrimDNSServerAddrType_Type()
)
crasPrimDNSServerAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasPrimDNSServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    crasPrimDNSServerAddrType.setDescription("The type of the address returned in 'crasPrimDNSServer'.")
_CrasPrimDNSServer_Type = InetAddress
_CrasPrimDNSServer_Object = MibTableColumn
crasPrimDNSServer = _CrasPrimDNSServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 26),
    _CrasPrimDNSServer_Type()
)
crasPrimDNSServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasPrimDNSServer.setStatus("current")
if mibBuilder.loadTexts:
    crasPrimDNSServer.setDescription("The IP address of the primary DNS server assigned by the managed entity to this client session.")
_CrasSecDNSServerAddrType_Type = InetAddressType
_CrasSecDNSServerAddrType_Object = MibTableColumn
crasSecDNSServerAddrType = _CrasSecDNSServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 27),
    _CrasSecDNSServerAddrType_Type()
)
crasSecDNSServerAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSecDNSServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    crasSecDNSServerAddrType.setDescription("The type of the address returned in 'crasSecDNSServer'.")
_CrasSecDNSServer_Type = InetAddress
_CrasSecDNSServer_Object = MibTableColumn
crasSecDNSServer = _CrasSecDNSServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 28),
    _CrasSecDNSServer_Type()
)
crasSecDNSServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSecDNSServer.setStatus("current")
if mibBuilder.loadTexts:
    crasSecDNSServer.setDescription("The IP address of the secondary DNS server assigned by the managed entity to this client session.")
_CrasDHCPServerAddrType_Type = InetAddressType
_CrasDHCPServerAddrType_Object = MibTableColumn
crasDHCPServerAddrType = _CrasDHCPServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 29),
    _CrasDHCPServerAddrType_Type()
)
crasDHCPServerAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasDHCPServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    crasDHCPServerAddrType.setDescription("The type of the address returned in 'crasDHCPServer'.")
_CrasDHCPServer_Type = InetAddress
_CrasDHCPServer_Object = MibTableColumn
crasDHCPServer = _CrasDHCPServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 30),
    _CrasDHCPServer_Type()
)
crasDHCPServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasDHCPServer.setStatus("current")
if mibBuilder.loadTexts:
    crasDHCPServer.setDescription("The IP address of the DHCP server assigned by the managed entity to this client session.")
_CrasSessionInPkts_Type = Counter64
_CrasSessionInPkts_Object = MibTableColumn
crasSessionInPkts = _CrasSessionInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 31),
    _CrasSessionInPkts_Type()
)
crasSessionInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionInPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasSessionInPkts.setDescription("The total number of packets received by this Remote Access session.")
_CrasSessionOutPkts_Type = Counter64
_CrasSessionOutPkts_Object = MibTableColumn
crasSessionOutPkts = _CrasSessionOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 32),
    _CrasSessionOutPkts_Type()
)
crasSessionOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasSessionOutPkts.setDescription("The total number of packets transmitted by this Remote Access Session.")
_CrasSessionInDropPkts_Type = Counter64
_CrasSessionInDropPkts_Object = MibTableColumn
crasSessionInDropPkts = _CrasSessionInDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 33),
    _CrasSessionInDropPkts_Type()
)
crasSessionInDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionInDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionInDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasSessionInDropPkts.setDescription("The total number of packets received for processing on this session which were dropped by the managed entity.")
_CrasSessionOutDropPkts_Type = Counter64
_CrasSessionOutDropPkts_Object = MibTableColumn
crasSessionOutDropPkts = _CrasSessionOutDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 34),
    _CrasSessionOutDropPkts_Type()
)
crasSessionOutDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionOutDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionOutDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasSessionOutDropPkts.setDescription("The total number of outgoing packets on this session which were dropped during transmit processing by the managed entity.")
_CrasSessionInOctets_Type = Counter64
_CrasSessionInOctets_Object = MibTableColumn
crasSessionInOctets = _CrasSessionInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 35),
    _CrasSessionInOctets_Type()
)
crasSessionInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionInOctets.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    crasSessionInOctets.setDescription("The total number of octets received by this Remote Access Session. This value is accumulated BEFORE determining whether or not the packet should be decompressed.")
_CrasSessionOutOctets_Type = Counter64
_CrasSessionOutOctets_Object = MibTableColumn
crasSessionOutOctets = _CrasSessionOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 36),
    _CrasSessionOutOctets_Type()
)
crasSessionOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessionOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    crasSessionOutOctets.setDescription("The total number of octets transmitted by this Remote Access Session. This value is accumulated AFTER determining whether or not the packet should be compressed.")
_CrasSessionState_Type = SessionStatus
_CrasSessionState_Object = MibTableColumn
crasSessionState = _CrasSessionState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 21, 1, 37),
    _CrasSessionState_Type()
)
crasSessionState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crasSessionState.setStatus("current")
if mibBuilder.loadTexts:
    crasSessionState.setDescription("The state of the remote access session corresponding to this conceptual row. The management entity may use this object to terminate an established session by setting value of the object to 'terminating'.")
_CrasActGroupTable_Object = MibTable
crasActGroupTable = _CrasActGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22)
)
if mibBuilder.loadTexts:
    crasActGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    crasActGroupTable.setDescription("This table lists all the currently active remote access user groups. For each group, it lists the attributes (group, aggregate activity, aggregate traffic), and status.")
_CrasActGroupEntry_Object = MibTableRow
crasActGroupEntry = _CrasActGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22, 1)
)
crasActGroupEntry.setIndexNames(
    (0, "CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasActGrpName"),
)
if mibBuilder.loadTexts:
    crasActGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    crasActGroupEntry.setDescription("Each entry contains the attributes, statistics and status of an active session.")


class _CrasActGrpName_Type(SnmpAdminString):
    """Custom type crasActGrpName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CrasActGrpName_Type.__name__ = "SnmpAdminString"
_CrasActGrpName_Object = MibTableColumn
crasActGrpName = _CrasActGrpName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22, 1, 1),
    _CrasActGrpName_Type()
)
crasActGrpName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crasActGrpName.setStatus("current")
if mibBuilder.loadTexts:
    crasActGrpName.setDescription("The name of the active user group corresponding to this entry.")


class _CrasActGrNumUsers_Type(Integer32):
    """Custom type crasActGrNumUsers based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CrasActGrNumUsers_Type.__name__ = "Integer32"
_CrasActGrNumUsers_Object = MibTableColumn
crasActGrNumUsers = _CrasActGrNumUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22, 1, 2),
    _CrasActGrNumUsers_Type()
)
crasActGrNumUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasActGrNumUsers.setStatus("current")
if mibBuilder.loadTexts:
    crasActGrNumUsers.setDescription("The number of users in this group currently connected to the managed device.")
_CrasActGrpInPkts_Type = Counter64
_CrasActGrpInPkts_Object = MibTableColumn
crasActGrpInPkts = _CrasActGrpInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22, 1, 3),
    _CrasActGrpInPkts_Type()
)
crasActGrpInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasActGrpInPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasActGrpInPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasActGrpInPkts.setDescription("The total number of packets received by this session.")
_CrasActGrpOutPkts_Type = Counter64
_CrasActGrpOutPkts_Object = MibTableColumn
crasActGrpOutPkts = _CrasActGrpOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22, 1, 4),
    _CrasActGrpOutPkts_Type()
)
crasActGrpOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasActGrpOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasActGrpOutPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasActGrpOutPkts.setDescription("The total number of packets transmitted by this session.")
_CrasActGrpInDropPkts_Type = Counter64
_CrasActGrpInDropPkts_Object = MibTableColumn
crasActGrpInDropPkts = _CrasActGrpInDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22, 1, 5),
    _CrasActGrpInDropPkts_Type()
)
crasActGrpInDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasActGrpInDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasActGrpInDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasActGrpInDropPkts.setDescription("The total number of packets dropped by this session which were received for processing.")
_CrasActGrpOutDropPkts_Type = Counter64
_CrasActGrpOutDropPkts_Object = MibTableColumn
crasActGrpOutDropPkts = _CrasActGrpOutDropPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22, 1, 6),
    _CrasActGrpOutDropPkts_Type()
)
crasActGrpOutDropPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasActGrpOutDropPkts.setStatus("current")
if mibBuilder.loadTexts:
    crasActGrpOutDropPkts.setUnits("Packets")
if mibBuilder.loadTexts:
    crasActGrpOutDropPkts.setDescription("The total number of outgoing packets which were dropped during transmit processing by this session.")
_CrasActGrpInOctets_Type = Counter64
_CrasActGrpInOctets_Object = MibTableColumn
crasActGrpInOctets = _CrasActGrpInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22, 1, 7),
    _CrasActGrpInOctets_Type()
)
crasActGrpInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasActGrpInOctets.setStatus("current")
if mibBuilder.loadTexts:
    crasActGrpInOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    crasActGrpInOctets.setDescription("The total number of octets received by this session.")
_CrasActGrpOutOctets_Type = Counter64
_CrasActGrpOutOctets_Object = MibTableColumn
crasActGrpOutOctets = _CrasActGrpOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 22, 1, 8),
    _CrasActGrpOutOctets_Type()
)
crasActGrpOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasActGrpOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    crasActGrpOutOctets.setUnits("Octets")
if mibBuilder.loadTexts:
    crasActGrpOutOctets.setDescription("The total number of octets transmitted by this session.")
_CrasEmailNumSessions_Type = Gauge32
_CrasEmailNumSessions_Object = MibScalar
crasEmailNumSessions = _CrasEmailNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 23),
    _CrasEmailNumSessions_Type()
)
crasEmailNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasEmailNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasEmailNumSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasEmailNumSessions.setDescription("The number of currently active Email proxy sessions.")
_CrasEmailCumulateSessions_Type = Counter32
_CrasEmailCumulateSessions_Object = MibScalar
crasEmailCumulateSessions = _CrasEmailCumulateSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 24),
    _CrasEmailCumulateSessions_Type()
)
crasEmailCumulateSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasEmailCumulateSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasEmailCumulateSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasEmailCumulateSessions.setDescription("The number of cumulative Email proxy sessions since system up.")
_CrasEmailPeakConcurrentSessions_Type = Unsigned32
_CrasEmailPeakConcurrentSessions_Object = MibScalar
crasEmailPeakConcurrentSessions = _CrasEmailPeakConcurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 25),
    _CrasEmailPeakConcurrentSessions_Type()
)
crasEmailPeakConcurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasEmailPeakConcurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasEmailPeakConcurrentSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasEmailPeakConcurrentSessions.setDescription("The number of peak concurrent Email proxy sessions since system up.")
_CrasIPSecNumSessions_Type = Gauge32
_CrasIPSecNumSessions_Object = MibScalar
crasIPSecNumSessions = _CrasIPSecNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 26),
    _CrasIPSecNumSessions_Type()
)
crasIPSecNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasIPSecNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasIPSecNumSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasIPSecNumSessions.setDescription("The number of currently active IPSec sessions.")
_CrasIPSecCumulateSessions_Type = Counter32
_CrasIPSecCumulateSessions_Object = MibScalar
crasIPSecCumulateSessions = _CrasIPSecCumulateSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 27),
    _CrasIPSecCumulateSessions_Type()
)
crasIPSecCumulateSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasIPSecCumulateSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasIPSecCumulateSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasIPSecCumulateSessions.setDescription("The number of cumulative IPSec sessions since system up.")
_CrasIPSecPeakConcurrentSessions_Type = Unsigned32
_CrasIPSecPeakConcurrentSessions_Object = MibScalar
crasIPSecPeakConcurrentSessions = _CrasIPSecPeakConcurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 28),
    _CrasIPSecPeakConcurrentSessions_Type()
)
crasIPSecPeakConcurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasIPSecPeakConcurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasIPSecPeakConcurrentSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasIPSecPeakConcurrentSessions.setDescription("The number of peak concurrent Email proxy sessions since system up.")
_CrasL2LNumSessions_Type = Gauge32
_CrasL2LNumSessions_Object = MibScalar
crasL2LNumSessions = _CrasL2LNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 29),
    _CrasL2LNumSessions_Type()
)
crasL2LNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasL2LNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasL2LNumSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasL2LNumSessions.setDescription("The number of currently active LAN to LAN sessions.")
_CrasL2LCumulateSessions_Type = Counter32
_CrasL2LCumulateSessions_Object = MibScalar
crasL2LCumulateSessions = _CrasL2LCumulateSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 30),
    _CrasL2LCumulateSessions_Type()
)
crasL2LCumulateSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasL2LCumulateSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasL2LCumulateSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasL2LCumulateSessions.setDescription("The number of cumulative LAN to LAN sessions since system up.")
_CrasL2LPeakConcurrentSessions_Type = Unsigned32
_CrasL2LPeakConcurrentSessions_Object = MibScalar
crasL2LPeakConcurrentSessions = _CrasL2LPeakConcurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 31),
    _CrasL2LPeakConcurrentSessions_Type()
)
crasL2LPeakConcurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasL2LPeakConcurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasL2LPeakConcurrentSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasL2LPeakConcurrentSessions.setDescription("The number of peak concurrent LAN to LAN sessions since system up.")
_CrasLBNumSessions_Type = Gauge32
_CrasLBNumSessions_Object = MibScalar
crasLBNumSessions = _CrasLBNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 32),
    _CrasLBNumSessions_Type()
)
crasLBNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasLBNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasLBNumSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasLBNumSessions.setDescription("The number of currently active Load Balancing sessions.")
_CrasLBCumulateSessions_Type = Counter32
_CrasLBCumulateSessions_Object = MibScalar
crasLBCumulateSessions = _CrasLBCumulateSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 33),
    _CrasLBCumulateSessions_Type()
)
crasLBCumulateSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasLBCumulateSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasLBCumulateSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasLBCumulateSessions.setDescription("The number of cumulative Load Balancing sessions since system up.")
_CrasLBPeakConcurrentSessions_Type = Unsigned32
_CrasLBPeakConcurrentSessions_Object = MibScalar
crasLBPeakConcurrentSessions = _CrasLBPeakConcurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 34),
    _CrasLBPeakConcurrentSessions_Type()
)
crasLBPeakConcurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasLBPeakConcurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasLBPeakConcurrentSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasLBPeakConcurrentSessions.setDescription("The number of peak concurrent Load Balancing sessions since system up.")
_CrasSVCNumSessions_Type = Gauge32
_CrasSVCNumSessions_Object = MibScalar
crasSVCNumSessions = _CrasSVCNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 35),
    _CrasSVCNumSessions_Type()
)
crasSVCNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSVCNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasSVCNumSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasSVCNumSessions.setDescription("The number of currently active SVC sessions.")
_CrasSVCCumulateSessions_Type = Counter32
_CrasSVCCumulateSessions_Object = MibScalar
crasSVCCumulateSessions = _CrasSVCCumulateSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 36),
    _CrasSVCCumulateSessions_Type()
)
crasSVCCumulateSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSVCCumulateSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasSVCCumulateSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasSVCCumulateSessions.setDescription("The number of cumulative SVC sessions since system up.")
_CrasSVCPeakConcurrentSessions_Type = Unsigned32
_CrasSVCPeakConcurrentSessions_Object = MibScalar
crasSVCPeakConcurrentSessions = _CrasSVCPeakConcurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 37),
    _CrasSVCPeakConcurrentSessions_Type()
)
crasSVCPeakConcurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSVCPeakConcurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasSVCPeakConcurrentSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasSVCPeakConcurrentSessions.setDescription("The number of peak concurrent SVC sessions since system up.")
_CrasWebvpnNumSessions_Type = Gauge32
_CrasWebvpnNumSessions_Object = MibScalar
crasWebvpnNumSessions = _CrasWebvpnNumSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 38),
    _CrasWebvpnNumSessions_Type()
)
crasWebvpnNumSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasWebvpnNumSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasWebvpnNumSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasWebvpnNumSessions.setDescription("The number of currently active Webvpn sessions.")
_CrasWebvpnCumulateSessions_Type = Counter32
_CrasWebvpnCumulateSessions_Object = MibScalar
crasWebvpnCumulateSessions = _CrasWebvpnCumulateSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 39),
    _CrasWebvpnCumulateSessions_Type()
)
crasWebvpnCumulateSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasWebvpnCumulateSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasWebvpnCumulateSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasWebvpnCumulateSessions.setDescription("The number of cumulative Webvpn sessions since system up.")
_CrasWebvpnPeakConcurrentSessions_Type = Unsigned32
_CrasWebvpnPeakConcurrentSessions_Object = MibScalar
crasWebvpnPeakConcurrentSessions = _CrasWebvpnPeakConcurrentSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 40),
    _CrasWebvpnPeakConcurrentSessions_Type()
)
crasWebvpnPeakConcurrentSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasWebvpnPeakConcurrentSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasWebvpnPeakConcurrentSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasWebvpnPeakConcurrentSessions.setDescription("The number of peak concurrent Webvpn sessions since system up.")
_CrasNumPeakSessions_Type = Unsigned32
_CrasNumPeakSessions_Object = MibScalar
crasNumPeakSessions = _CrasNumPeakSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 3, 41),
    _CrasNumPeakSessions_Type()
)
crasNumPeakSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumPeakSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasNumPeakSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasNumPeakSessions.setDescription("The number of peak RA sessions since system up.")
_CrasFailures_ObjectIdentity = ObjectIdentity
crasFailures = _CrasFailures_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4)
)
_CrasFailuresGlobals_ObjectIdentity = ObjectIdentity
crasFailuresGlobals = _CrasFailuresGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 1)
)
_CrasNumTotalFailures_Type = Counter64
_CrasNumTotalFailures_Object = MibScalar
crasNumTotalFailures = _CrasNumTotalFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 1, 1),
    _CrasNumTotalFailures_Type()
)
crasNumTotalFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumTotalFailures.setStatus("current")
if mibBuilder.loadTexts:
    crasNumTotalFailures.setDescription("The number of attempts to establish sessions which failed, since the last reboot of the managed device.")


class _CrasNumDeclinedSessions_Type(Unsigned32):
    """Custom type crasNumDeclinedSessions based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CrasNumDeclinedSessions_Type.__name__ = "Unsigned32"
_CrasNumDeclinedSessions_Object = MibScalar
crasNumDeclinedSessions = _CrasNumDeclinedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 1, 2),
    _CrasNumDeclinedSessions_Type()
)
crasNumDeclinedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumDeclinedSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasNumDeclinedSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasNumDeclinedSessions.setDescription("The number of session setup attempts, counted since the last time the notification 'ciscoRasTooManyFailedAuths' was issued, which were declined due to authentication or authorization failure.")
_CrasNumSetupFailInsufResources_Type = Counter64
_CrasNumSetupFailInsufResources_Object = MibScalar
crasNumSetupFailInsufResources = _CrasNumSetupFailInsufResources_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 1, 3),
    _CrasNumSetupFailInsufResources_Type()
)
crasNumSetupFailInsufResources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumSetupFailInsufResources.setStatus("current")
if mibBuilder.loadTexts:
    crasNumSetupFailInsufResources.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasNumSetupFailInsufResources.setDescription("The number of session setup attempts that failed due to insufficient resources.")
_CrasNumAbortedSessions_Type = Counter64
_CrasNumAbortedSessions_Object = MibScalar
crasNumAbortedSessions = _CrasNumAbortedSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 1, 4),
    _CrasNumAbortedSessions_Type()
)
crasNumAbortedSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumAbortedSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasNumAbortedSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasNumAbortedSessions.setDescription("The number of sessions which were successfully setup but were since terminated abnormally.")
_CrasFailGlobalCntl_ObjectIdentity = ObjectIdentity
crasFailGlobalCntl = _CrasFailGlobalCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 2)
)


class _CrasFailTableSize_Type(Unsigned32):
    """Custom type crasFailTableSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CrasFailTableSize_Type.__name__ = "Unsigned32"
_CrasFailTableSize_Object = MibScalar
crasFailTableSize = _CrasFailTableSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 2, 1),
    _CrasFailTableSize_Type()
)
crasFailTableSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crasFailTableSize.setStatus("current")
if mibBuilder.loadTexts:
    crasFailTableSize.setDescription("The window size of the Remote Access Failure tables. The failure tables for session and group failures maintain only the last crasFailTableSize number of failure records. A value of 0 for this MIB variable indicates that archiving of the failures is disabled. An implementation may choose suitable minimum and maximum values for this element based on the local policy and available resources. If an SNMP SET request specifies a value outside this window for this element, a BAD VALUE may be returned.")
_CrasSessFailures_ObjectIdentity = ObjectIdentity
crasSessFailures = _CrasSessFailures_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3)
)
_CrasSessFailTable_Object = MibTable
crasSessFailTable = _CrasSessFailTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1)
)
if mibBuilder.loadTexts:
    crasSessFailTable.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailTable.setDescription("This table records the last 'N' session failures, where 'N' is the value of the MIB element 'crasFailTableSize' defined earlier. A failure could be a failure to establish a session ('setup' failure) or a failure of a session after it was established ('operational' failure).")
_CrasSessFailEntry_Object = MibTableRow
crasSessFailEntry = _CrasSessFailEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1)
)
crasSessFailEntry.setIndexNames(
    (0, "CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailIndex"),
)
if mibBuilder.loadTexts:
    crasSessFailEntry.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailEntry.setDescription("Each entry contains the attributes associated with a remote access session failure.")
_CrasSessFailIndex_Type = FailureRecordIndex
_CrasSessFailIndex_Object = MibTableColumn
crasSessFailIndex = _CrasSessFailIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 1),
    _CrasSessFailIndex_Type()
)
crasSessFailIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crasSessFailIndex.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailIndex.setDescription("The index of the session failure table. The value of the index is a number which begins at one and is incremented with each session failure. The value of this object will wrap at 4,294,967,295.")
_CrasSessFailUsername_Type = SnmpAdminString
_CrasSessFailUsername_Object = MibTableColumn
crasSessFailUsername = _CrasSessFailUsername_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 2),
    _CrasSessFailUsername_Type()
)
crasSessFailUsername.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailUsername.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailUsername.setDescription("The name of the user associated with this failed remote access session.")
_CrasSessFailGroupname_Type = SnmpAdminString
_CrasSessFailGroupname_Object = MibTableColumn
crasSessFailGroupname = _CrasSessFailGroupname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 3),
    _CrasSessFailGroupname_Type()
)
crasSessFailGroupname.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailGroupname.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailGroupname.setDescription("The name of the user group to which this failed remote access session belongs.")


class _CrasSessFailType_Type(Integer32):
    """Custom type crasSessFailType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("setupFailure", 1),
          ("operationalFailure", 2))
    )


_CrasSessFailType_Type.__name__ = "Integer32"
_CrasSessFailType_Object = MibTableColumn
crasSessFailType = _CrasSessFailType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 4),
    _CrasSessFailType_Type()
)
crasSessFailType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailType.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailType.setDescription("The type of the failure: 1 = failure occurred during session setup 2 = failed occurred after the session was setup successfully.")


class _CrasSessFailReason_Type(Integer32):
    """Custom type crasSessFailReason based on Integer32"""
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
        *(("other", 1),
          ("internalError", 2),
          ("authenticationFailure", 3),
          ("authorizationFailure", 4),
          ("sysCapExceeded", 5),
          ("peerAbortRequest", 6),
          ("peerLost", 7),
          ("operRequest", 8))
    )


_CrasSessFailReason_Type.__name__ = "Integer32"
_CrasSessFailReason_Object = MibTableColumn
crasSessFailReason = _CrasSessFailReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 5),
    _CrasSessFailReason_Type()
)
crasSessFailReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailReason.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailReason.setDescription("The reason for the failure. Possible reasons include: 1 = other (error which cannot be classified in any of the types listed below). 2 = internal error occurred 3 = failed to authenticate the peer/user 4 = failed to authorize the peer/user 5 = system capacity exceeded (memory, cpu, max users etc) 6 = peer requested to abort the session or the setup 7 = lost peer's heartbeat 8 = local management request.")
_CrasSessFailTime_Type = TimeStamp
_CrasSessFailTime_Object = MibTableColumn
crasSessFailTime = _CrasSessFailTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 6),
    _CrasSessFailTime_Type()
)
crasSessFailTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailTime.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailTime.setDescription("The value of the MIB element 'sysUpTime' at the time of the failure.")
_CrasSessFailSessionIndex_Type = SessionIndex
_CrasSessFailSessionIndex_Object = MibTableColumn
crasSessFailSessionIndex = _CrasSessFailSessionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 7),
    _CrasSessFailSessionIndex_Type()
)
crasSessFailSessionIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailSessionIndex.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailSessionIndex.setDescription("The index of the session which failed (in case this was an operational failure). In case of setup failures (where the value of 'crasSessFailType' of this conceptual row is 'operationalFailure'), the value of this object is undefined and should not be processed.")
_CrasSessFailISPAddrType_Type = InetAddressType
_CrasSessFailISPAddrType_Object = MibTableColumn
crasSessFailISPAddrType = _CrasSessFailISPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 8),
    _CrasSessFailISPAddrType_Type()
)
crasSessFailISPAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailISPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailISPAddrType.setDescription("The type of the address returned in 'crasSessFailISPAddr'.")
_CrasSessFailISPAddr_Type = InetAddress
_CrasSessFailISPAddr_Object = MibTableColumn
crasSessFailISPAddr = _CrasSessFailISPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 9),
    _CrasSessFailISPAddr_Type()
)
crasSessFailISPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailISPAddr.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailISPAddr.setDescription("The public address of the peer.")
_CrasSessFailLocalAddrType_Type = InetAddressType
_CrasSessFailLocalAddrType_Object = MibTableColumn
crasSessFailLocalAddrType = _CrasSessFailLocalAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 10),
    _CrasSessFailLocalAddrType_Type()
)
crasSessFailLocalAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailLocalAddrType.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailLocalAddrType.setDescription("The type of the address returned in 'crasSessFailLocalAddr'.")
_CrasSessFailLocalAddr_Type = InetAddress
_CrasSessFailLocalAddr_Object = MibTableColumn
crasSessFailLocalAddr = _CrasSessFailLocalAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 1, 1, 11),
    _CrasSessFailLocalAddr_Type()
)
crasSessFailLocalAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasSessFailLocalAddr.setStatus("current")
if mibBuilder.loadTexts:
    crasSessFailLocalAddr.setDescription("The address assigned to the peer by the local address management mechanism. In case no address was assigned to the peer when the failure occurred, this MIB variable would contain the IPv4 address value 0.0.0.0")
_CrasFailLastFailIndex_Type = FailureRecordIndex
_CrasFailLastFailIndex_Object = MibScalar
crasFailLastFailIndex = _CrasFailLastFailIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 3, 2),
    _CrasFailLastFailIndex_Type()
)
crasFailLastFailIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasFailLastFailIndex.setStatus("current")
if mibBuilder.loadTexts:
    crasFailLastFailIndex.setDescription("The value of column 'crasSessFailIndex' corresponding to the last row added to the crasSessFailTable. The value of this object is undefined and should not be processed by the management entity if the value of the object 'crasFailTableSize' is 0.")
_CrasGroupFailures_ObjectIdentity = ObjectIdentity
crasGroupFailures = _CrasGroupFailures_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 4)
)
_CrasGrpFailTable_Object = MibTable
crasGrpFailTable = _CrasGrpFailTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 4, 1)
)
if mibBuilder.loadTexts:
    crasGrpFailTable.setStatus("current")
if mibBuilder.loadTexts:
    crasGrpFailTable.setDescription("This table records the last 'N' occurrences of failures (setup or operational) per user group, where 'N' is the value of the MIB element 'crasFailTableSize' defined earlier. When 'N' entries have been created, the failure information about a new user group must be created by deleting the oldest entry in this table.")
_CrasGrpFailEntry_Object = MibTableRow
crasGrpFailEntry = _CrasGrpFailEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 4, 1, 1)
)
crasGrpFailEntry.setIndexNames(
    (0, "CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGrpFailGroupname"),
)
if mibBuilder.loadTexts:
    crasGrpFailEntry.setStatus("current")
if mibBuilder.loadTexts:
    crasGrpFailEntry.setDescription("Each entry contains the summary of failures for a specific user group.")


class _CrasGrpFailGroupname_Type(SnmpAdminString):
    """Custom type crasGrpFailGroupname based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CrasGrpFailGroupname_Type.__name__ = "SnmpAdminString"
_CrasGrpFailGroupname_Object = MibTableColumn
crasGrpFailGroupname = _CrasGrpFailGroupname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 4, 1, 1, 1),
    _CrasGrpFailGroupname_Type()
)
crasGrpFailGroupname.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    crasGrpFailGroupname.setStatus("current")
if mibBuilder.loadTexts:
    crasGrpFailGroupname.setDescription("The name of the user group to which this failure record corresponds. This is the index of the group failure table.")
_CrasGrpFailNumFailAuths_Type = Counter64
_CrasGrpFailNumFailAuths_Object = MibTableColumn
crasGrpFailNumFailAuths = _CrasGrpFailNumFailAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 4, 1, 1, 2),
    _CrasGrpFailNumFailAuths_Type()
)
crasGrpFailNumFailAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGrpFailNumFailAuths.setStatus("current")
if mibBuilder.loadTexts:
    crasGrpFailNumFailAuths.setDescription("The number of sessions belonging to this group which failed authentication; counted since last reboot.")
_CrasGrpFailNumResourceFailures_Type = Counter64
_CrasGrpFailNumResourceFailures_Object = MibTableColumn
crasGrpFailNumResourceFailures = _CrasGrpFailNumResourceFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 4, 1, 1, 3),
    _CrasGrpFailNumResourceFailures_Type()
)
crasGrpFailNumResourceFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGrpFailNumResourceFailures.setStatus("current")
if mibBuilder.loadTexts:
    crasGrpFailNumResourceFailures.setDescription("The number of session setup attempts which failed due to insufficient resources.")
_CrasGrpFailNumDeclined_Type = Counter64
_CrasGrpFailNumDeclined_Object = MibTableColumn
crasGrpFailNumDeclined = _CrasGrpFailNumDeclined_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 4, 1, 1, 4),
    _CrasGrpFailNumDeclined_Type()
)
crasGrpFailNumDeclined.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGrpFailNumDeclined.setStatus("current")
if mibBuilder.loadTexts:
    crasGrpFailNumDeclined.setDescription("The number of session setup attempts which were declined by the managed entity due to local policy. These would include sessions which were denied due to rate control settings.")
_CrasGrpFailNumTerminatedMgmt_Type = Counter64
_CrasGrpFailNumTerminatedMgmt_Object = MibTableColumn
crasGrpFailNumTerminatedMgmt = _CrasGrpFailNumTerminatedMgmt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 4, 1, 1, 5),
    _CrasGrpFailNumTerminatedMgmt_Type()
)
crasGrpFailNumTerminatedMgmt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGrpFailNumTerminatedMgmt.setStatus("current")
if mibBuilder.loadTexts:
    crasGrpFailNumTerminatedMgmt.setDescription("The number of established sessions which were terminated by explicit management action. The termination may have been triggered locally or based on a request from the peer.")
_CrasGrpFailNumTerminatedOther_Type = Counter64
_CrasGrpFailNumTerminatedOther_Object = MibTableColumn
crasGrpFailNumTerminatedOther = _CrasGrpFailNumTerminatedOther_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 4, 4, 1, 1, 6),
    _CrasGrpFailNumTerminatedOther_Type()
)
crasGrpFailNumTerminatedOther.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasGrpFailNumTerminatedOther.setStatus("current")
if mibBuilder.loadTexts:
    crasGrpFailNumTerminatedOther.setDescription("The number of established sessions which were terminated due to insufficient reasons, internal error or other reasons not caused by management action.")
_CrasSecurity_ObjectIdentity = ObjectIdentity
crasSecurity = _CrasSecurity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 5)
)
_CrasSecurityGlobals_ObjectIdentity = ObjectIdentity
crasSecurityGlobals = _CrasSecurityGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 5, 1)
)
_CrasNumDisabledAccounts_Type = Counter64
_CrasNumDisabledAccounts_Object = MibScalar
crasNumDisabledAccounts = _CrasNumDisabledAccounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 5, 1, 1),
    _CrasNumDisabledAccounts_Type()
)
crasNumDisabledAccounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasNumDisabledAccounts.setStatus("current")
if mibBuilder.loadTexts:
    crasNumDisabledAccounts.setUnits("Users")
if mibBuilder.loadTexts:
    crasNumDisabledAccounts.setDescription("The total number of user accounts which were disabled due to repeated login failures.")
_CrasThresholds_ObjectIdentity = ObjectIdentity
crasThresholds = _CrasThresholds_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 6)
)


class _CrasThrMaxSessions_Type(Integer32):
    """Custom type crasThrMaxSessions based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CrasThrMaxSessions_Type.__name__ = "Integer32"
_CrasThrMaxSessions_Object = MibScalar
crasThrMaxSessions = _CrasThrMaxSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 6, 1),
    _CrasThrMaxSessions_Type()
)
crasThrMaxSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasThrMaxSessions.setStatus("current")
if mibBuilder.loadTexts:
    crasThrMaxSessions.setUnits("Sessions")
if mibBuilder.loadTexts:
    crasThrMaxSessions.setDescription("The maximum number of sessions which are successfully setup after which the managed entity should alert the network management entity using the notification 'ciscoRasTooManySessions', if the notification has been enabled. A value of 0 indicates that the threshold has not been set.")


class _CrasThrMaxFailedAuths_Type(Unsigned32):
    """Custom type crasThrMaxFailedAuths based on Unsigned32"""
    defaultValue = 4294967295

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CrasThrMaxFailedAuths_Type.__name__ = "Unsigned32"
_CrasThrMaxFailedAuths_Object = MibScalar
crasThrMaxFailedAuths = _CrasThrMaxFailedAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 6, 2),
    _CrasThrMaxFailedAuths_Type()
)
crasThrMaxFailedAuths.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasThrMaxFailedAuths.setStatus("current")
if mibBuilder.loadTexts:
    crasThrMaxFailedAuths.setDescription("The value of object 'crasNumDeclinedSessions' at which the managed entity should alert the network management entity using the notification 'ciscoRasTooManyFailedAuths', if the notification has been enabled. A value of 0 indicates that the threshold has not been set.")


class _CrasThrMaxThroughput_Type(Integer32):
    """Custom type crasThrMaxThroughput based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CrasThrMaxThroughput_Type.__name__ = "Integer32"
_CrasThrMaxThroughput_Object = MibScalar
crasThrMaxThroughput = _CrasThrMaxThroughput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 6, 3),
    _CrasThrMaxThroughput_Type()
)
crasThrMaxThroughput.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    crasThrMaxThroughput.setStatus("current")
if mibBuilder.loadTexts:
    crasThrMaxThroughput.setUnits("Octets Per Second")
if mibBuilder.loadTexts:
    crasThrMaxThroughput.setDescription("The highest throughput of the Remote Access Service at which the managed entity should alert the network management entity using the notification 'ciscoRasTooHighThroughput', if the notification has been enabled. The notification is disabled till the value of the aggregate throughput of the managed entity drops below the value of this object. A value of 0 indicates that the threshold has not been set.")
_CrasNotifCntl_ObjectIdentity = ObjectIdentity
crasNotifCntl = _CrasNotifCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 7)
)


class _CrasCntlTooManySessions_Type(TruthValue):
    """Custom type crasCntlTooManySessions based on TruthValue"""
    defaultValue = 2


_CrasCntlTooManySessions_Type.__name__ = "TruthValue"
_CrasCntlTooManySessions_Object = MibScalar
crasCntlTooManySessions = _CrasCntlTooManySessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 7, 1),
    _CrasCntlTooManySessions_Type()
)
crasCntlTooManySessions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crasCntlTooManySessions.setStatus("current")
if mibBuilder.loadTexts:
    crasCntlTooManySessions.setDescription("This object defines the administrative state of sending the trap to signal the violation of the Max session threshold.")


class _CrasCntlTooManyFailedAuths_Type(TruthValue):
    """Custom type crasCntlTooManyFailedAuths based on TruthValue"""
    defaultValue = 2


_CrasCntlTooManyFailedAuths_Type.__name__ = "TruthValue"
_CrasCntlTooManyFailedAuths_Object = MibScalar
crasCntlTooManyFailedAuths = _CrasCntlTooManyFailedAuths_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 7, 2),
    _CrasCntlTooManyFailedAuths_Type()
)
crasCntlTooManyFailedAuths.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crasCntlTooManyFailedAuths.setStatus("current")
if mibBuilder.loadTexts:
    crasCntlTooManyFailedAuths.setDescription("This object defines the administrative state of sending the trap to signal the violation of the Max authentication failure count threshold.")


class _CrasCntlTooHighThroughput_Type(TruthValue):
    """Custom type crasCntlTooHighThroughput based on TruthValue"""
    defaultValue = 2


_CrasCntlTooHighThroughput_Type.__name__ = "TruthValue"
_CrasCntlTooHighThroughput_Object = MibScalar
crasCntlTooHighThroughput = _CrasCntlTooHighThroughput_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 1, 7, 3),
    _CrasCntlTooHighThroughput_Type()
)
crasCntlTooHighThroughput.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    crasCntlTooHighThroughput.setStatus("current")
if mibBuilder.loadTexts:
    crasCntlTooHighThroughput.setDescription("This object defines the administrative state of sending the trap to signal the violation of the Max throughput threshold.")
_CiscoRasMonitorMIBConform_ObjectIdentity = ObjectIdentity
ciscoRasMonitorMIBConform = _CiscoRasMonitorMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2)
)
_CiscoRasMonitorMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoRasMonitorMIBCompliances = _CiscoRasMonitorMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 1)
)
_CiscoRasMonitorMIBGroups_ObjectIdentity = ObjectIdentity
ciscoRasMonitorMIBGroups = _CiscoRasMonitorMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2)
)

# Managed Objects groups

ciscoRasCapacityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 1)
)
ciscoRasCapacityGroup.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasMaxSessionsSupportable"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasMaxUsersSupportable"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasMaxGroupsSupportable"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumCryptoAccelerators"))
)
if mibBuilder.loadTexts:
    ciscoRasCapacityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasCapacityGroup.setDescription("This group consists of the MIB objects pertaining to Remote Access Service capacity parameters defined in the Cisco Remote Access MIB.")

ciscoRasResourceUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 2)
)
ciscoRasResourceUsageGroup.setObjects(
    ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalBwUsage")
)
if mibBuilder.loadTexts:
    ciscoRasResourceUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasResourceUsageGroup.setDescription("This group consists of the MIB objects pertaining to Remote Access Service resource usage parameters defined in the Cisco Remote Access MIB.")

ciscoRasActivityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 3)
)
ciscoRasActivityGroup.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumPrevSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumUsers"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalInPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalOutPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalInOctets"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalOutOctets"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalInDecompOctets"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalOutUncompOctets"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalInDropPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalOutDropPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasAuthenMethod"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasAuthorMethod"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionDuration"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasLocalAddressType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasLocalAddress"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasISPAddressType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasISPAddress"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionProtocol"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasProtocolElement"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionEncryptionAlgo"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionPktAuthenAlgo"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionCompressionAlgo"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasHeartbeatInterval"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasClientVendorString"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasClientVersionString"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasClientOSVendorString"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasClientOSVersionString"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasPrimWINSServerAddrType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasPrimWINSServer"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSecWINSServerAddrType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSecWINSServer"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasPrimDNSServerAddrType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasPrimDNSServer"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSecDNSServerAddrType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSecDNSServer"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasDHCPServerAddrType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasDHCPServer"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionInPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionOutPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionInDropPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionOutDropPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionInOctets"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionOutOctets"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessionState"))
)
if mibBuilder.loadTexts:
    ciscoRasActivityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasActivityGroup.setDescription("This group consists of the MIB objects pertaining to the Cisco Remote Access MIB Activity group. Following are definitions of some terms used in this compliance group: User: A remote access user. Group: A collection of remote access users grouped and managed together as a single entity for administrative convenience. ISP: Internet Service Provider. Crypto Accelerator 'Crypto Accelerator' denotes a device which the managed entity uses to offload some or all computations pertaining to cryptographic operations. Session A connection terminating on the managed device which has been established to provide remote access connectivity to a user.")

ciscoRasGrpActivityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 4)
)
ciscoRasGrpActivityGroup.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumGroups"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasActGrNumUsers"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasActGrpInPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasActGrpOutPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasActGrpInDropPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasActGrpOutDropPkts"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasActGrpInOctets"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasActGrpOutOctets"))
)
if mibBuilder.loadTexts:
    ciscoRasGrpActivityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasGrpActivityGroup.setDescription("This group consists of the MIB objects pertaining to activity of user groups.")

ciscoRasMandatoryFailureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 5)
)
ciscoRasMandatoryFailureGroup.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumTotalFailures"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumDeclinedSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumAbortedSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasFailTableSize"))
)
if mibBuilder.loadTexts:
    ciscoRasMandatoryFailureGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasMandatoryFailureGroup.setDescription("This group categorizes objects pertaining to failures in the Remote Access Service which are essential for successful monitoring of the service.")

ciscoRasOptionalFailureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 6)
)
ciscoRasOptionalFailureGroup.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumSetupFailInsufResources"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailUsername"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailGroupname"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailReason"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailTime"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailSessionIndex"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailISPAddr"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailLocalAddr"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailISPAddrType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSessFailLocalAddrType"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasFailLastFailIndex"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGrpFailNumFailAuths"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGrpFailNumResourceFailures"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGrpFailNumDeclined"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGrpFailNumTerminatedMgmt"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGrpFailNumTerminatedOther"))
)
if mibBuilder.loadTexts:
    ciscoRasOptionalFailureGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasOptionalFailureGroup.setDescription("This group categorizes optional objects pertaining to failures in the Remote Access Service.")

ciscoRasSecurityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 7)
)
ciscoRasSecurityGroup.setObjects(
    ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumDisabledAccounts")
)
if mibBuilder.loadTexts:
    ciscoRasSecurityGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasSecurityGroup.setDescription("This group categorizes objects pertaining to the monitoring state of security in the Remote Access Service.")

ciscoRasThresholdsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 8)
)
ciscoRasThresholdsGroup.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasThrMaxSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasThrMaxFailedAuths"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasThrMaxThroughput"))
)
if mibBuilder.loadTexts:
    ciscoRasThresholdsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasThresholdsGroup.setDescription("This group categorizes objects which are used to establish baseline values of metrics instrumenting the Remote Access Service.")

ciscoRasNotificationCntlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 9)
)
ciscoRasNotificationCntlGroup.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasCntlTooManySessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasCntlTooManyFailedAuths"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasCntlTooHighThroughput"))
)
if mibBuilder.loadTexts:
    ciscoRasNotificationCntlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasNotificationCntlGroup.setDescription("This group of objects controls the sending of notifications defined in this MIB module.")

ciscoRasActivityGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 11)
)
ciscoRasActivityGroupRev1.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasEmailNumSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasEmailCumulateSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasEmailPeakConcurrentSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasIPSecNumSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasIPSecCumulateSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasIPSecPeakConcurrentSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasL2LNumSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasL2LCumulateSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasL2LPeakConcurrentSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasLBNumSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasLBCumulateSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasLBPeakConcurrentSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSVCNumSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSVCCumulateSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasSVCPeakConcurrentSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasWebvpnNumSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasWebvpnCumulateSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasWebvpnPeakConcurrentSessions"))
)
if mibBuilder.loadTexts:
    ciscoRasActivityGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoRasActivityGroupRev1.setDescription("This group contains activity information related to sessions.")


# Notification objects

ciscoRasTooManySessions = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 0, 1)
)
ciscoRasTooManySessions.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumUsers"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasMaxSessionsSupportable"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasMaxUsersSupportable"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasThrMaxSessions"))
)
if mibBuilder.loadTexts:
    ciscoRasTooManySessions.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRasTooManySessions.setDescription("This notification is generated when the managed entity detects that the number of sessions established exceeds the set threshold crasThrMaxSessions. Once the notification has been issued, further notifications are suppressed till the value returns below the specified threshold.")

ciscoRasTooManyFailedAuths = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 0, 2)
)
ciscoRasTooManyFailedAuths.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasNumDeclinedSessions"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasThrMaxFailedAuths"))
)
if mibBuilder.loadTexts:
    ciscoRasTooManyFailedAuths.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRasTooManyFailedAuths.setDescription("This notification is generated when the managed entity detects that the number of login attempts (over all users) exceeds the set threshold for throughput (crasThrMaxFailedAuths). Once the notification has been issued, further notifications are suppressed till the value returns below the specified threshold.")

ciscoRasTooHighThroughput = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 0, 3)
)
ciscoRasTooHighThroughput.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalInOctets"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasGlobalOutOctets"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "crasThrMaxThroughput"))
)
if mibBuilder.loadTexts:
    ciscoRasTooHighThroughput.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRasTooHighThroughput.setDescription("This notification is generated when the managed entity detects that the current throughput of the device exceeds the set threshold for throughput (crasThrMaxThroughput). Once the notification has been issued, further notiifcations are suppressed till the value returns below the specified threshold.")


# Notifications groups

ciscoRasNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 2, 10)
)
ciscoRasNotificationsGroup.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasTooHighThroughput"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasTooManyFailedAuths"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasTooManySessions"))
)
if mibBuilder.loadTexts:
    ciscoRasNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRasNotificationsGroup.setDescription("This group contains the notifications for the Remote Access MIB.")


# Agent capabilities


# Module compliance

ciscoRasMonitorMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 1, 1)
)
ciscoRasMonitorMIBCompliance.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasCapacityGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasResourceUsageGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasActivityGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasMandatoryFailureGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasGrpActivityGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasOptionalFailureGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasSecurityGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasThresholdsGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasNotificationsGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasNotificationCntlGroup"))
)
if mibBuilder.loadTexts:
    ciscoRasMonitorMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoRasMonitorMIBCompliance.setDescription("The compliance statement for SNMP entities the Cisco Remote Access Monitoring MIB.")

ciscoRasMonitorMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 392, 2, 1, 2)
)
ciscoRasMonitorMIBComplianceRev1.setObjects(
      *(("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasCapacityGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasResourceUsageGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasActivityGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasActivityGroupRev1"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasMandatoryFailureGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasGrpActivityGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasOptionalFailureGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasSecurityGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasThresholdsGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasNotificationsGroup"),
        ("CISCO-REMOTE-ACCESS-MONITOR-MIB", "ciscoRasNotificationCntlGroup"))
)
if mibBuilder.loadTexts:
    ciscoRasMonitorMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRasMonitorMIBComplianceRev1.setDescription("The compliance statement for SNMP entities the Cisco Remote Access Monitoring MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-REMOTE-ACCESS-MONITOR-MIB",
    **{"RasProtocol": RasProtocol,
       "UserAuthenMethod": UserAuthenMethod,
       "UserAuthorMethod": UserAuthorMethod,
       "SessionEncrAlgo": SessionEncrAlgo,
       "SessionAuthAlgo": SessionAuthAlgo,
       "SessionCompressionAlgo": SessionCompressionAlgo,
       "SessionStatus": SessionStatus,
       "SessionIndex": SessionIndex,
       "FailureRecordIndex": FailureRecordIndex,
       "ciscoRemoteAccessMonitorMIB": ciscoRemoteAccessMonitorMIB,
       "ciscoRasMonitorMIBNotifs": ciscoRasMonitorMIBNotifs,
       "ciscoRasTooManySessions": ciscoRasTooManySessions,
       "ciscoRasTooManyFailedAuths": ciscoRasTooManyFailedAuths,
       "ciscoRasTooHighThroughput": ciscoRasTooHighThroughput,
       "ciscoRasMonitorMIBObjects": ciscoRasMonitorMIBObjects,
       "crasCapacity": crasCapacity,
       "crasMaxSessionsSupportable": crasMaxSessionsSupportable,
       "crasMaxUsersSupportable": crasMaxUsersSupportable,
       "crasMaxGroupsSupportable": crasMaxGroupsSupportable,
       "crasNumCryptoAccelerators": crasNumCryptoAccelerators,
       "crasResourceUsage": crasResourceUsage,
       "crasGlobalBwUsage": crasGlobalBwUsage,
       "crasActivity": crasActivity,
       "crasNumSessions": crasNumSessions,
       "crasNumPrevSessions": crasNumPrevSessions,
       "crasNumUsers": crasNumUsers,
       "crasNumGroups": crasNumGroups,
       "crasGlobalInPkts": crasGlobalInPkts,
       "crasGlobalOutPkts": crasGlobalOutPkts,
       "crasGlobalInOctets": crasGlobalInOctets,
       "crasGlobalInDecompOctets": crasGlobalInDecompOctets,
       "crasGlobalOutOctets": crasGlobalOutOctets,
       "crasGlobalOutUncompOctets": crasGlobalOutUncompOctets,
       "crasGlobalInDropPkts": crasGlobalInDropPkts,
       "crasGlobalOutDropPkts": crasGlobalOutDropPkts,
       "crasSessionTable": crasSessionTable,
       "crasSessionEntry": crasSessionEntry,
       "crasUsername": crasUsername,
       "crasGroup": crasGroup,
       "crasSessionIndex": crasSessionIndex,
       "crasAuthenMethod": crasAuthenMethod,
       "crasAuthorMethod": crasAuthorMethod,
       "crasSessionDuration": crasSessionDuration,
       "crasLocalAddressType": crasLocalAddressType,
       "crasLocalAddress": crasLocalAddress,
       "crasISPAddressType": crasISPAddressType,
       "crasISPAddress": crasISPAddress,
       "crasSessionProtocol": crasSessionProtocol,
       "crasProtocolElement": crasProtocolElement,
       "crasSessionEncryptionAlgo": crasSessionEncryptionAlgo,
       "crasSessionPktAuthenAlgo": crasSessionPktAuthenAlgo,
       "crasSessionCompressionAlgo": crasSessionCompressionAlgo,
       "crasHeartbeatInterval": crasHeartbeatInterval,
       "crasClientVendorString": crasClientVendorString,
       "crasClientVersionString": crasClientVersionString,
       "crasClientOSVendorString": crasClientOSVendorString,
       "crasClientOSVersionString": crasClientOSVersionString,
       "crasPrimWINSServerAddrType": crasPrimWINSServerAddrType,
       "crasPrimWINSServer": crasPrimWINSServer,
       "crasSecWINSServerAddrType": crasSecWINSServerAddrType,
       "crasSecWINSServer": crasSecWINSServer,
       "crasPrimDNSServerAddrType": crasPrimDNSServerAddrType,
       "crasPrimDNSServer": crasPrimDNSServer,
       "crasSecDNSServerAddrType": crasSecDNSServerAddrType,
       "crasSecDNSServer": crasSecDNSServer,
       "crasDHCPServerAddrType": crasDHCPServerAddrType,
       "crasDHCPServer": crasDHCPServer,
       "crasSessionInPkts": crasSessionInPkts,
       "crasSessionOutPkts": crasSessionOutPkts,
       "crasSessionInDropPkts": crasSessionInDropPkts,
       "crasSessionOutDropPkts": crasSessionOutDropPkts,
       "crasSessionInOctets": crasSessionInOctets,
       "crasSessionOutOctets": crasSessionOutOctets,
       "crasSessionState": crasSessionState,
       "crasActGroupTable": crasActGroupTable,
       "crasActGroupEntry": crasActGroupEntry,
       "crasActGrpName": crasActGrpName,
       "crasActGrNumUsers": crasActGrNumUsers,
       "crasActGrpInPkts": crasActGrpInPkts,
       "crasActGrpOutPkts": crasActGrpOutPkts,
       "crasActGrpInDropPkts": crasActGrpInDropPkts,
       "crasActGrpOutDropPkts": crasActGrpOutDropPkts,
       "crasActGrpInOctets": crasActGrpInOctets,
       "crasActGrpOutOctets": crasActGrpOutOctets,
       "crasEmailNumSessions": crasEmailNumSessions,
       "crasEmailCumulateSessions": crasEmailCumulateSessions,
       "crasEmailPeakConcurrentSessions": crasEmailPeakConcurrentSessions,
       "crasIPSecNumSessions": crasIPSecNumSessions,
       "crasIPSecCumulateSessions": crasIPSecCumulateSessions,
       "crasIPSecPeakConcurrentSessions": crasIPSecPeakConcurrentSessions,
       "crasL2LNumSessions": crasL2LNumSessions,
       "crasL2LCumulateSessions": crasL2LCumulateSessions,
       "crasL2LPeakConcurrentSessions": crasL2LPeakConcurrentSessions,
       "crasLBNumSessions": crasLBNumSessions,
       "crasLBCumulateSessions": crasLBCumulateSessions,
       "crasLBPeakConcurrentSessions": crasLBPeakConcurrentSessions,
       "crasSVCNumSessions": crasSVCNumSessions,
       "crasSVCCumulateSessions": crasSVCCumulateSessions,
       "crasSVCPeakConcurrentSessions": crasSVCPeakConcurrentSessions,
       "crasWebvpnNumSessions": crasWebvpnNumSessions,
       "crasWebvpnCumulateSessions": crasWebvpnCumulateSessions,
       "crasWebvpnPeakConcurrentSessions": crasWebvpnPeakConcurrentSessions,
       "crasNumPeakSessions": crasNumPeakSessions,
       "crasFailures": crasFailures,
       "crasFailuresGlobals": crasFailuresGlobals,
       "crasNumTotalFailures": crasNumTotalFailures,
       "crasNumDeclinedSessions": crasNumDeclinedSessions,
       "crasNumSetupFailInsufResources": crasNumSetupFailInsufResources,
       "crasNumAbortedSessions": crasNumAbortedSessions,
       "crasFailGlobalCntl": crasFailGlobalCntl,
       "crasFailTableSize": crasFailTableSize,
       "crasSessFailures": crasSessFailures,
       "crasSessFailTable": crasSessFailTable,
       "crasSessFailEntry": crasSessFailEntry,
       "crasSessFailIndex": crasSessFailIndex,
       "crasSessFailUsername": crasSessFailUsername,
       "crasSessFailGroupname": crasSessFailGroupname,
       "crasSessFailType": crasSessFailType,
       "crasSessFailReason": crasSessFailReason,
       "crasSessFailTime": crasSessFailTime,
       "crasSessFailSessionIndex": crasSessFailSessionIndex,
       "crasSessFailISPAddrType": crasSessFailISPAddrType,
       "crasSessFailISPAddr": crasSessFailISPAddr,
       "crasSessFailLocalAddrType": crasSessFailLocalAddrType,
       "crasSessFailLocalAddr": crasSessFailLocalAddr,
       "crasFailLastFailIndex": crasFailLastFailIndex,
       "crasGroupFailures": crasGroupFailures,
       "crasGrpFailTable": crasGrpFailTable,
       "crasGrpFailEntry": crasGrpFailEntry,
       "crasGrpFailGroupname": crasGrpFailGroupname,
       "crasGrpFailNumFailAuths": crasGrpFailNumFailAuths,
       "crasGrpFailNumResourceFailures": crasGrpFailNumResourceFailures,
       "crasGrpFailNumDeclined": crasGrpFailNumDeclined,
       "crasGrpFailNumTerminatedMgmt": crasGrpFailNumTerminatedMgmt,
       "crasGrpFailNumTerminatedOther": crasGrpFailNumTerminatedOther,
       "crasSecurity": crasSecurity,
       "crasSecurityGlobals": crasSecurityGlobals,
       "crasNumDisabledAccounts": crasNumDisabledAccounts,
       "crasThresholds": crasThresholds,
       "crasThrMaxSessions": crasThrMaxSessions,
       "crasThrMaxFailedAuths": crasThrMaxFailedAuths,
       "crasThrMaxThroughput": crasThrMaxThroughput,
       "crasNotifCntl": crasNotifCntl,
       "crasCntlTooManySessions": crasCntlTooManySessions,
       "crasCntlTooManyFailedAuths": crasCntlTooManyFailedAuths,
       "crasCntlTooHighThroughput": crasCntlTooHighThroughput,
       "ciscoRasMonitorMIBConform": ciscoRasMonitorMIBConform,
       "ciscoRasMonitorMIBCompliances": ciscoRasMonitorMIBCompliances,
       "ciscoRasMonitorMIBCompliance": ciscoRasMonitorMIBCompliance,
       "ciscoRasMonitorMIBComplianceRev1": ciscoRasMonitorMIBComplianceRev1,
       "ciscoRasMonitorMIBGroups": ciscoRasMonitorMIBGroups,
       "ciscoRasCapacityGroup": ciscoRasCapacityGroup,
       "ciscoRasResourceUsageGroup": ciscoRasResourceUsageGroup,
       "ciscoRasActivityGroup": ciscoRasActivityGroup,
       "ciscoRasGrpActivityGroup": ciscoRasGrpActivityGroup,
       "ciscoRasMandatoryFailureGroup": ciscoRasMandatoryFailureGroup,
       "ciscoRasOptionalFailureGroup": ciscoRasOptionalFailureGroup,
       "ciscoRasSecurityGroup": ciscoRasSecurityGroup,
       "ciscoRasThresholdsGroup": ciscoRasThresholdsGroup,
       "ciscoRasNotificationCntlGroup": ciscoRasNotificationCntlGroup,
       "ciscoRasNotificationsGroup": ciscoRasNotificationsGroup,
       "ciscoRasActivityGroupRev1": ciscoRasActivityGroupRev1}
)
