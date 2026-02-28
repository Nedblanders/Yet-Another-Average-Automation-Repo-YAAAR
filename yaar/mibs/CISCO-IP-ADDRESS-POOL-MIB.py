# SNMP MIB module (CISCO-IP-ADDRESS-POOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-ADDRESS-POOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:36:22 2026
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

(IpAddrPoolInstanceIdentifier,
 IpAddrPoolInstanceIdentifierOrZero,
 IpAddressPoolGroupName,
 IpAddressPoolGroupNameOrNull,
 IpAddressPoolNameOrNull,
 IpAddressPoolThresholdUnits) = mibBuilder.importSymbols(
    "CISCO-IP-ADDRESS-POOL-TC-MIB",
    "IpAddrPoolInstanceIdentifier",
    "IpAddrPoolInstanceIdentifierOrZero",
    "IpAddressPoolGroupName",
    "IpAddressPoolGroupNameOrNull",
    "IpAddressPoolNameOrNull",
    "IpAddressPoolThresholdUnits")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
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
 RowPointer,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIpAddressPoolMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748)
)
if mibBuilder.loadTexts:
    ciscoIpAddressPoolMIB.setRevisions(
        ("2010-02-02 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIpAddressPoolMIB.setLastUpdated("201006070000Z")
if mibBuilder.loadTexts:
    ciscoIpAddressPoolMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpAddressPoolMIB.setContactInfo("Cisco Systems, Inc. Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Telephone: +1 800 553-NETS Email: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpAddressPoolMIB.setDescription("This MIB modules defines objects that describe common aspects of IP address pools. IP Address Pool Manager ======================= The IP address pool manager consists of the software that maintains IP address pools and supports the following capabilities: - Create an IP address pool group. - Destroy an IP address pool group. - Create an IP address pool and add it to an IP address pool group. - Remove an IP address pool from an IP address pool group and destroy it. - Create a range of IP addresses and add it to an IP address pool. - Remove a range of IP addresses from an IP address pool and destroy it. - Allocate an IP address from an IP address pool. - Return a previously allocated IP address to the IP address pool that it was allocated from. - Create a set of IP prefixes and adding it to an IP address pool. - Remove a set of IP prefixes from an IP address pool and destroy it. - Allocate an IP prefix from an IP address pool. - Return a previously allocated IP prefix to the IP address pool that it was allocated from. IP Address Pool =============== An IP address pool consists of a collection of IP addresses from which a client (e.g., PPP or DHCP) can allocate an IP address for the purpose of assigning it to a remote peer. This collection consists of a one or more range of IP addresses. Observe that human interfaces allow a user to specify ranges of IP addresses using a variety of means to simplify the process. For example, a human interface may simply allow a user to specify a subnet. No matter what abstraction a human interface employs, the end result is always one or more range of IP addresses. Thus, this MIB module abstracts an IP address pool as one or more range of IP addresses. This places the burden on any application employing other abstractions to transform to the abstraction defined by this MIB module. Alternatively, an IP address pool can also consist of a collection of IP prefixes from which a client can allocate an IP prefix for the purpose of assigning it to a remote peer. This collection consists of one or more set of IP prefixes. Observe that the term 'IP prefix' here can refer to an IPv4 subnet or an IPv6 prefix. IP Address Pool Group ===================== An IP address pool group contains the IP address pools belonging to the same administrative domain. Examples of administrative domains include a Virtual Route Forwarding (VRF) instance and a Virtual Private Network (VPN). Observe that the IP addresses contained by the IP address pools in two distinct IP address pool groups may overlap. IP Address Pool Threshold Monitoring ==================================== An IP address pool manager maintains a number of gauges for the purpose of monitoring the number of allocated IP addresses. We refer to these gauges as 'in-use gauges'. Each in-use gauge has a corresponding state that can have one of two values: 1) Off The IP address pool manager monitors the number of allocated addresses or prefixes. If this value is greater than or equal to the configured rising threshold and the previous value was less than the same rising threshold, then the IP address manager transitions the state to 'On'. 2) On The IP address pool manager monitors the number of allocated addresses or prefixes. If the value is less than or equal to the configured falling threshold and the previous value was greater than the same falling threshold, then the IP address manager transitions the state to 'Off'. Observe that while the values of the configured rising and falling thresholds may be the same, this may result in undesirable behavior (i.e., the IP address pool manager may generate more threshold crossing notifications than desirable). The IP address pool manager only generates threshold crossing notifications when it transitions the corresponding state of an in-use gauge and the value of ciapSystemNotifyEnable is 'true'. The IP address pool manager may maintain in-use gauges for the following: - A range of IP addresses comprising an IP address pool - A set of IP prefixes comprising an IP address pool - An IP address pool - An IP address pool group Observe that the IP address pool manager must initialize the state of each in-use gauge to 'Off' for threshold monitoring to operate in the prescribed manner.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIpAddressPoolMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIpAddressPoolMIBNotifs = _CiscoIpAddressPoolMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 0)
)
_CiscoIpAddressPoolMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpAddressPoolMIBObjects = _CiscoIpAddressPoolMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1)
)
_CiapGlobal_ObjectIdentity = ObjectIdentity
ciapGlobal = _CiapGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 1)
)


class _CiapGlobalNotifyEnable_Type(TruthValue):
    """Custom type ciapGlobalNotifyEnable based on TruthValue"""
    defaultValue = 2


_CiapGlobalNotifyEnable_Type.__name__ = "TruthValue"
_CiapGlobalNotifyEnable_Object = MibScalar
ciapGlobalNotifyEnable = _CiapGlobalNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 1, 1),
    _CiapGlobalNotifyEnable_Type()
)
ciapGlobalNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciapGlobalNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciapGlobalNotifyEnable.setDescription("This object specifies whether the IP address pool manager generates notifications defined by this MIB module.")


class _CiapGlobalThresholdUnits_Type(IpAddressPoolThresholdUnits):
    """Custom type ciapGlobalThresholdUnits based on IpAddressPoolThresholdUnits"""
    defaultValue = 2


_CiapGlobalThresholdUnits_Type.__name__ = "IpAddressPoolThresholdUnits"
_CiapGlobalThresholdUnits_Object = MibScalar
ciapGlobalThresholdUnits = _CiapGlobalThresholdUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 1, 2),
    _CiapGlobalThresholdUnits_Type()
)
ciapGlobalThresholdUnits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciapGlobalThresholdUnits.setStatus("current")
if mibBuilder.loadTexts:
    ciapGlobalThresholdUnits.setDescription("This object specifies the units for ciapGlobalThresholdRising and ciapGlobalThresholdLow.")


class _CiapGlobalThresholdRising_Type(Unsigned32):
    """Custom type ciapGlobalThresholdRising based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapGlobalThresholdRising_Type.__name__ = "Unsigned32"
_CiapGlobalThresholdRising_Object = MibScalar
ciapGlobalThresholdRising = _CiapGlobalThresholdRising_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 1, 3),
    _CiapGlobalThresholdRising_Type()
)
ciapGlobalThresholdRising.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciapGlobalThresholdRising.setStatus("current")
if mibBuilder.loadTexts:
    ciapGlobalThresholdRising.setDescription("This object specifies the default rising threshold for in-use gauges maintained by the IP address pool manager. This value must be greater than or equal to the value of ciapSystemThresholdFalling. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")


class _CiapGlobalThresholdFalling_Type(Unsigned32):
    """Custom type ciapGlobalThresholdFalling based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapGlobalThresholdFalling_Type.__name__ = "Unsigned32"
_CiapGlobalThresholdFalling_Object = MibScalar
ciapGlobalThresholdFalling = _CiapGlobalThresholdFalling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 1, 4),
    _CiapGlobalThresholdFalling_Type()
)
ciapGlobalThresholdFalling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciapGlobalThresholdFalling.setStatus("current")
if mibBuilder.loadTexts:
    ciapGlobalThresholdFalling.setDescription("This object specifies the default falling threshold for in-use gauges maintained by the IP address pool manager. This value must be less than or equal to the value of ciapSystemThresholdRising. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")
_CiapPools_ObjectIdentity = ObjectIdentity
ciapPools = _CiapPools_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2)
)
_CiapPoolIdNext_Type = IpAddrPoolInstanceIdentifierOrZero
_CiapPoolIdNext_Object = MibScalar
ciapPoolIdNext = _CiapPoolIdNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 1),
    _CiapPoolIdNext_Type()
)
ciapPoolIdNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapPoolIdNext.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolIdNext.setDescription("This object indicates the next available identifier for the creation of a new row in the ciapPoolTable. If no available identifier exists, then this object has the value '0'.")
_CiapPoolTable_Object = MibTable
ciapPoolTable = _CiapPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ciapPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolTable.setDescription("This table lists the IP address pools maintained by the IP address pool manager.")
_CiapPoolEntry_Object = MibTableRow
ciapPoolEntry = _CiapPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1)
)
ciapPoolEntry.setIndexNames(
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolId"),
)
if mibBuilder.loadTexts:
    ciapPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolEntry.setDescription("An entry describes an single IP address pool. A peer SNMP entity may create an IP address pool by setting an instance of ciapPoolStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these options must specify these limitations in an agent capabilities statement. Other management entities (e.g., the local console) may perform actions resulting in the creation of an IP address pool. In these cases, the IP address pool manager must automatically create a row in the ciapPoolTable. A peer SNMP entity may destroy an IP address pool by setting the corresponding instance of ciapPoolStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capabilities statement. Other management entities may perform actions resulting in the destruction of an IP address pool. In these cases, the IP address pool manager must automatically destroy the corresponding row in the ciapPoolTable.")
_CiapPoolId_Type = IpAddrPoolInstanceIdentifier
_CiapPoolId_Object = MibTableColumn
ciapPoolId = _CiapPoolId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 1),
    _CiapPoolId_Type()
)
ciapPoolId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciapPoolId.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolId.setDescription("This object uniquely identifies the IP address pool.")
_CiapPoolStatus_Type = RowStatus
_CiapPoolStatus_Object = MibTableColumn
ciapPoolStatus = _CiapPoolStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 2),
    _CiapPoolStatus_Type()
)
ciapPoolStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolStatus.setDescription("This object specifies the status of this IP address pool. The following columns must be valid before activating this IP address pool: - ciapPoolStorage - ciapPoolName - ciapPoolType - ciapPoolContainedIn - ciapPoolThresholdUnits - ciapPoolThresholdRising - ciapPoolThresholdFalling However, these objects specify valid default values. Thus, it is possible to use create-and-go row creation semantics without setting additional columns. An implementation must allow an EMS/NMS to modify any column when this IP address pool is 'active', including corresponding columns in tables that have a one-to-one or sparse dependent relationship on the ciapPoolTable. An implementation must document any variation in a corresponding agent capabilities statement.")


class _CiapPoolStorage_Type(StorageType):
    """Custom type ciapPoolStorage based on StorageType"""
    defaultValue = 2


_CiapPoolStorage_Type.__name__ = "StorageType"
_CiapPoolStorage_Object = MibTableColumn
ciapPoolStorage = _CiapPoolStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 3),
    _CiapPoolStorage_Type()
)
ciapPoolStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolStorage.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolStorage.setDescription("This object specifies the memory realization of this IP address pool.")


class _CiapPoolName_Type(IpAddressPoolNameOrNull):
    """Custom type ciapPoolName based on IpAddressPoolNameOrNull"""
    defaultValue = OctetString("")


_CiapPoolName_Type.__name__ = "IpAddressPoolNameOrNull"
_CiapPoolName_Object = MibTableColumn
ciapPoolName = _CiapPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 4),
    _CiapPoolName_Type()
)
ciapPoolName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolName.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolName.setDescription("This object indicates the name assigned to this IP address pool. This name must uniquely identify an IP address pool in the context of the IP address pool manager. Observe that an implementation may reserve names for special IP address pools. For example, an IP address may reserve the name 'default' to denote the default IP address pool. An implementation should document reserved names in a corresponding agent capabilities statement.")


class _CiapPoolType_Type(Integer32):
    """Custom type ciapPoolType based on Integer32"""
    defaultValue = 2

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
        *(("other", 1),
          ("shared", 2),
          ("local", 3),
          ("dhcp", 4))
    )


_CiapPoolType_Type.__name__ = "Integer32"
_CiapPoolType_Object = MibTableColumn
ciapPoolType = _CiapPoolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 5),
    _CiapPoolType_Type()
)
ciapPoolType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolType.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolType.setDescription("This object specifies the how the system uses this IP address pool: 'other' The implementation of the MIB module does not recognize this IP address pool's type. 'shared' The system uses this IP address pool regardless of the entity (e.g., IPCP, IPsec, DHCP) allocating IP addresses from this IP address pool. Sometimes we use the term 'untyped pool' to refer to an IP address pool used in this manner. 'local' The system restricts the use this IP address pool to assign IP addresses to peers when establishing a connection (e.g., PPP and IPsec) to the system. 'dhcp' The system restricts the use of this IP address pool to a DHCP server.")


class _CiapPoolContainedIn_Type(IpAddressPoolGroupNameOrNull):
    """Custom type ciapPoolContainedIn based on IpAddressPoolGroupNameOrNull"""
    defaultValue = OctetString("")


_CiapPoolContainedIn_Type.__name__ = "IpAddressPoolGroupNameOrNull"
_CiapPoolContainedIn_Object = MibTableColumn
ciapPoolContainedIn = _CiapPoolContainedIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 6),
    _CiapPoolContainedIn_Type()
)
ciapPoolContainedIn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolContainedIn.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolContainedIn.setDescription("This object specifies the name of the IP address pool group to which this IP address pool belongs. If the value of this column is the null string, then the pool does not belong to any IP address pool group. Observe that an implementation may reserve names for special IP address pool groups. For example, an IP address may reserve the name 'default' to denote the default Virtual Route Forwarding (VRF) instance. An implementation should document reserved names in a corresponding agent capabilities statement.")
_CiapPoolThresholdUnits_Type = IpAddressPoolThresholdUnits
_CiapPoolThresholdUnits_Object = MibTableColumn
ciapPoolThresholdUnits = _CiapPoolThresholdUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 7),
    _CiapPoolThresholdUnits_Type()
)
ciapPoolThresholdUnits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolThresholdUnits.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolThresholdUnits.setUnits("IP addresses")
if mibBuilder.loadTexts:
    ciapPoolThresholdUnits.setDescription("This object specifies the units for the corresponding instances of ciapPoolThresholdRising and ciapPoolThresholdFalling. The value of ciapGlobalThresholdUnits.0 specifies the default value for newly created instances of this object.")


class _CiapPoolThresholdRising_Type(Unsigned32):
    """Custom type ciapPoolThresholdRising based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapPoolThresholdRising_Type.__name__ = "Unsigned32"
_CiapPoolThresholdRising_Object = MibTableColumn
ciapPoolThresholdRising = _CiapPoolThresholdRising_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 8),
    _CiapPoolThresholdRising_Type()
)
ciapPoolThresholdRising.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolThresholdRising.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolThresholdRising.setDescription("This object specifies the rising threshold for the in-use gauge corresponding to this IP address pool, which must have a value greater than or equal to the corresponding instance of ciapPoolThresholdFalling. If this value is '0' and the corresponding instance of ciapPoolThresholdFalling is '0', then the IP address pool manager does not monitor this IP address pool for threshold crossing events. The value of ciapGlobalThresholdRising.0 specifies the default value for newly created instances of this object. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")


class _CiapPoolThresholdFalling_Type(Unsigned32):
    """Custom type ciapPoolThresholdFalling based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapPoolThresholdFalling_Type.__name__ = "Unsigned32"
_CiapPoolThresholdFalling_Object = MibTableColumn
ciapPoolThresholdFalling = _CiapPoolThresholdFalling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 9),
    _CiapPoolThresholdFalling_Type()
)
ciapPoolThresholdFalling.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolThresholdFalling.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolThresholdFalling.setDescription("This object specifies the falling threshold for the in-use gauge corresponding to this IP address pool, which must have a value less than or equal to the corresponding instance of ciapPoolThresholdRising. If this value is '0' and the corresponding instance of ciapPoolThresholdRising is '0', then the IP address pool manager does not monitor this IP address pool for threshold crossing events. The value of ciapGlobalThresholdFalling.0 specifies the default value for newly created instances of this object. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")
_CiapPoolAddressesInUse_Type = Gauge32
_CiapPoolAddressesInUse_Object = MibTableColumn
ciapPoolAddressesInUse = _CiapPoolAddressesInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 10),
    _CiapPoolAddressesInUse_Type()
)
ciapPoolAddressesInUse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolAddressesInUse.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolAddressesInUse.setUnits("IP addresses/prefixes")
if mibBuilder.loadTexts:
    ciapPoolAddressesInUse.setDescription("This object indicates the number of IP addresses or prefixes allocated from this IP address pool.")
_CiapPoolAddressesFree_Type = Gauge32
_CiapPoolAddressesFree_Object = MibTableColumn
ciapPoolAddressesFree = _CiapPoolAddressesFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 2, 1, 11),
    _CiapPoolAddressesFree_Type()
)
ciapPoolAddressesFree.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPoolAddressesFree.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolAddressesFree.setUnits("IP addresses/prefixes")
if mibBuilder.loadTexts:
    ciapPoolAddressesFree.setDescription("This object indicates the number of available IP addresses or prefixes in this IP address pool.")
_CiapPoolTableChanged_Type = TimeStamp
_CiapPoolTableChanged_Object = MibScalar
ciapPoolTableChanged = _CiapPoolTableChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 3),
    _CiapPoolTableChanged_Type()
)
ciapPoolTableChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapPoolTableChanged.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolTableChanged.setDescription("This object indicates the value of sysUpTime the last time one of the following changes occurred to the ciapPoolTable: - A row was created and added to the ciapPoolTable. - A row was removed from the ciapPoolTable and destroyed. - An instance of an object in the row was modified, including objects contained by the ciapPoolTable and tables that have a one-to-one or sparse dependent relationship on the ciapPoolTable.")
_CiapRangeTable_Object = MibTable
ciapRangeTable = _CiapRangeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4)
)
if mibBuilder.loadTexts:
    ciapRangeTable.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeTable.setDescription("This table lists the ranges of IP addresses contained by each IP address pool maintained by the IP address pool manager.")
_CiapRangeEntry_Object = MibTableRow
ciapRangeEntry = _CiapRangeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1)
)
ciapRangeEntry.setIndexNames(
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolId"),
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeAddressType"),
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeAddressLower"),
)
if mibBuilder.loadTexts:
    ciapRangeEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeEntry.setDescription("An entry describes a single range of IP addresses contained by an IP address pool. A peer SNMP entity may create a range of IP addresses by setting an instance of ciapRangeStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these options must specify these limitations in an agent capabilities statement. Other management entities (e.g., the local console) may perform actions resulting in the creation of a range of IP addresses. In these cases, the IP address pool manager must automatically create a row in the ciapRangeTable. A peer SNMP entity may destroy a range of IP addresses by setting the corresponding instance of ciapRangeStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capabilities statement. Other management entities may perform actions resulting in the destruction of a range of IP addresses. In these cases, the IP address pool manager must automatically destroy the corresponding row in the ciapRangeTable.")
_CiapRangeAddressType_Type = InetAddressType
_CiapRangeAddressType_Object = MibTableColumn
ciapRangeAddressType = _CiapRangeAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 1),
    _CiapRangeAddressType_Type()
)
ciapRangeAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciapRangeAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeAddressType.setDescription("This object indicates the type of IP address denoted by the ciapRangeAddressLower and ciapRangeAddressUpper.")


class _CiapRangeAddressLower_Type(InetAddress):
    """Custom type ciapRangeAddressLower based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_CiapRangeAddressLower_Type.__name__ = "InetAddress"
_CiapRangeAddressLower_Object = MibTableColumn
ciapRangeAddressLower = _CiapRangeAddressLower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 2),
    _CiapRangeAddressLower_Type()
)
ciapRangeAddressLower.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciapRangeAddressLower.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeAddressLower.setDescription("This object indicates the first IP address in this range of IP addresses.")
_CiapRangeStatus_Type = RowStatus
_CiapRangeStatus_Object = MibTableColumn
ciapRangeStatus = _CiapRangeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 3),
    _CiapRangeStatus_Type()
)
ciapRangeStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapRangeStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeStatus.setDescription("This object specifies the status of this range of IP addresses. The following columns must be valid before activating this range of IP addresses: - ciapRangeStorage - ciapRangeAddressUpper - ciapRangeCacheSize - ciapRangeRecycleDelay - ciapRangePriority - ciapRangeThresholdUnits - ciapRangeThresholdRising - ciapRangeThresholdFalling An implementation must allow an EMS/NMS to modify any column when this range of IP addresses is 'active', including corresponding columns in tables that have a one-to-one or sparse dependent relationship on the ciapRangeTable. An implementation must document any variation in a corresponding agent capabilities statement.")


class _CiapRangeStorage_Type(StorageType):
    """Custom type ciapRangeStorage based on StorageType"""
    defaultValue = 2


_CiapRangeStorage_Type.__name__ = "StorageType"
_CiapRangeStorage_Object = MibTableColumn
ciapRangeStorage = _CiapRangeStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 4),
    _CiapRangeStorage_Type()
)
ciapRangeStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapRangeStorage.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeStorage.setDescription("This object specifies the memory realization of this range of IP addresses.")
_CiapRangeAddressUpper_Type = InetAddress
_CiapRangeAddressUpper_Object = MibTableColumn
ciapRangeAddressUpper = _CiapRangeAddressUpper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 5),
    _CiapRangeAddressUpper_Type()
)
ciapRangeAddressUpper.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapRangeAddressUpper.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeAddressUpper.setDescription("This object specifies the last IP address in this range of IP addresses. This value must denote an IP address greater than or equal to the IP address indicated by the corresponding instance of ciapRangeAddressLower.")


class _CiapRangeCacheSize_Type(Unsigned32):
    """Custom type ciapRangeCacheSize based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapRangeCacheSize_Type.__name__ = "Unsigned32"
_CiapRangeCacheSize_Object = MibTableColumn
ciapRangeCacheSize = _CiapRangeCacheSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 6),
    _CiapRangeCacheSize_Type()
)
ciapRangeCacheSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapRangeCacheSize.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeCacheSize.setUnits("IP addresses")
if mibBuilder.loadTexts:
    ciapRangeCacheSize.setDescription("This object specifies the size of the address cache associated with this range of IP addresses. The address cache provides a list of IP addresses most recently returned to this range of IP addresses. The IP address pool manager always allocates IP addresses from the address cache first. If an implementation does not support address caching, then it must report a value of zero for this object and it must not allow write access to this object.")


class _CiapRangeRecycleDelay_Type(Unsigned32):
    """Custom type ciapRangeRecycleDelay based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapRangeRecycleDelay_Type.__name__ = "Unsigned32"
_CiapRangeRecycleDelay_Object = MibTableColumn
ciapRangeRecycleDelay = _CiapRangeRecycleDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 7),
    _CiapRangeRecycleDelay_Type()
)
ciapRangeRecycleDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapRangeRecycleDelay.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeRecycleDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    ciapRangeRecycleDelay.setDescription("This object specifies the time the IP address pool manager holds an IP address after its return before making it available for reallocation. Observe that the IP addresses held by the IP address pool manager are considered in use until actually returned to the pool. If an implementation does not support delayed recycling of IP addresses, then it must always report a value of zero for this object and it must not allow write access to this object.")


class _CiapRangePriority_Type(Unsigned32):
    """Custom type ciapRangePriority based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiapRangePriority_Type.__name__ = "Unsigned32"
_CiapRangePriority_Object = MibTableColumn
ciapRangePriority = _CiapRangePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 8),
    _CiapRangePriority_Type()
)
ciapRangePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapRangePriority.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangePriority.setDescription("This object specifies the relative priority assigned to this range of IP addresses. The IP address pool manager allocates IP addresses from ranges of IP addresses based on a range's assigned priority, where higher values specify higher priority.")
_CiapRangeThresholdUnits_Type = IpAddressPoolThresholdUnits
_CiapRangeThresholdUnits_Object = MibTableColumn
ciapRangeThresholdUnits = _CiapRangeThresholdUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 9),
    _CiapRangeThresholdUnits_Type()
)
ciapRangeThresholdUnits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapRangeThresholdUnits.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeThresholdUnits.setDescription("This object specifies the units for the corresponding instances of ciapRangeThresholdRising and ciapRangeThresholdFalling. The value of ciapGlobalThresholdUnits.0 specifies the default value for newly created instances of this object.")


class _CiapRangeThresholdRising_Type(Unsigned32):
    """Custom type ciapRangeThresholdRising based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapRangeThresholdRising_Type.__name__ = "Unsigned32"
_CiapRangeThresholdRising_Object = MibTableColumn
ciapRangeThresholdRising = _CiapRangeThresholdRising_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 10),
    _CiapRangeThresholdRising_Type()
)
ciapRangeThresholdRising.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapRangeThresholdRising.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeThresholdRising.setDescription("This object specifies the rising threshold for the in-use gauge corresponding to this range of IP addresses, which must have a value greater than or equal to the corresponding instance of ciapRangeThresholdFalling. If this value is '0' and the corresponding instance of ciapRangeThresholdFalling is '0', then the IP address pool manager does not monitor this range of IP addresses for threshold crossing events. The value of ciapGlobalThresholdRising.0 specifies the default value for newly created instances of this object. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")


class _CiapRangeThresholdFalling_Type(Unsigned32):
    """Custom type ciapRangeThresholdFalling based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapRangeThresholdFalling_Type.__name__ = "Unsigned32"
_CiapRangeThresholdFalling_Object = MibTableColumn
ciapRangeThresholdFalling = _CiapRangeThresholdFalling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 11),
    _CiapRangeThresholdFalling_Type()
)
ciapRangeThresholdFalling.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapRangeThresholdFalling.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeThresholdFalling.setDescription("This object specifies the falling threshold for the in-use gauge corresponding to this range of IP addresses, which must have a value less than or equal to the corresponding instance of ciapRangeThresholdRising. If this value is '0' and the corresponding instance of ciapRangeThresholdRising is '0', then the IP address pool manager does not monitor this range of IP addresses for threshold crossing events. The value of ciapGlobalThresholdFalling.0 specifies the default value for newly created instances of this object. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")
_CiapRangeAddressesInUse_Type = Gauge32
_CiapRangeAddressesInUse_Object = MibTableColumn
ciapRangeAddressesInUse = _CiapRangeAddressesInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 12),
    _CiapRangeAddressesInUse_Type()
)
ciapRangeAddressesInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapRangeAddressesInUse.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeAddressesInUse.setUnits("IP addresses")
if mibBuilder.loadTexts:
    ciapRangeAddressesInUse.setDescription("This object indicates the number of IP addresses allocated from this range of IP addresses.")
_CiapRangeAddressesFree_Type = Gauge32
_CiapRangeAddressesFree_Object = MibTableColumn
ciapRangeAddressesFree = _CiapRangeAddressesFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 4, 1, 13),
    _CiapRangeAddressesFree_Type()
)
ciapRangeAddressesFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapRangeAddressesFree.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeAddressesFree.setUnits("IP addresses")
if mibBuilder.loadTexts:
    ciapRangeAddressesFree.setDescription("This object indicates the number of available IP addresses in this range of IP addresses.")
_CiapRangeTableChanged_Type = TimeStamp
_CiapRangeTableChanged_Object = MibScalar
ciapRangeTableChanged = _CiapRangeTableChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 5),
    _CiapRangeTableChanged_Type()
)
ciapRangeTableChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapRangeTableChanged.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeTableChanged.setDescription("This object indicates the value of sysUpTime the last time one of the following changes occurred to the ciapRangeTable: - A row was created and added to the ciapRangeTable. - A row was removed from the ciapRangeTable and destroyed. - An instance of an object in the row was modified, including objects contained by the ciapRangeTable and tables that have a one-to-one or sparse dependent relationship on the ciapRangeTable.")
_CiapPrefixTable_Object = MibTable
ciapPrefixTable = _CiapPrefixTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6)
)
if mibBuilder.loadTexts:
    ciapPrefixTable.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixTable.setDescription("This table lists the IP prefixes contained by each IP address pool maintained by the IP address pool manager.")
_CiapPrefixEntry_Object = MibTableRow
ciapPrefixEntry = _CiapPrefixEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1)
)
ciapPrefixEntry.setIndexNames(
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolId"),
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixType"),
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixAddress"),
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixAddressMask"),
)
if mibBuilder.loadTexts:
    ciapPrefixEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixEntry.setDescription("An entry describes a single set of IP prefixes contained by an IP address pool. In this context, an IP prefix also describes a IPv4 subnet. A peer SNMP entity may create a set of IP prefixes by setting an instance of ciapPrefixStatus to 'createAndWait' or 'createAndGo'. Observe that an implementation that does not support these options must specify these limitations in an agent capabilities statement. Other management entities (e.g., the local console) may perform actions resulting in the creation of a set of IP prefixes. In these cases, the IP address pool manager must automatically create a row in the ciapPrefixTable. A peer SNMP enitty may destroy a set of IP prefixes by setting the corresponding instance of ciapPrefixStatus to 'destroy'. Observe that an implementation that does not support this option must specify this limitation in an agent capabilities statement. Other management entities may perform action resulting in the destruction of a set of IP prefixes. In these cases, the IP address pool manager must automatically destroy the corresponding row in the ciapPrefixTable.")
_CiapPrefixType_Type = InetAddressType
_CiapPrefixType_Object = MibTableColumn
ciapPrefixType = _CiapPrefixType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 1),
    _CiapPrefixType_Type()
)
ciapPrefixType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciapPrefixType.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixType.setDescription("This object indicates the type of IP address denoted by ciapPrefixAddress and ciapPrefixMask.")


class _CiapPrefixAddress_Type(InetAddress):
    """Custom type ciapPrefixAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_CiapPrefixAddress_Type.__name__ = "InetAddress"
_CiapPrefixAddress_Object = MibTableColumn
ciapPrefixAddress = _CiapPrefixAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 2),
    _CiapPrefixAddress_Type()
)
ciapPrefixAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciapPrefixAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixAddress.setDescription("This object indicates the first IP prefix in this set of IP prefixes when bitwise AND'ed with the corresponding instance of ciapPrefixAddressMask.")


class _CiapPrefixAddressMask_Type(InetAddress):
    """Custom type ciapPrefixAddressMask based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_CiapPrefixAddressMask_Type.__name__ = "InetAddress"
_CiapPrefixAddressMask_Object = MibTableColumn
ciapPrefixAddressMask = _CiapPrefixAddressMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 3),
    _CiapPrefixAddressMask_Type()
)
ciapPrefixAddressMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciapPrefixAddressMask.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixAddressMask.setDescription("This object indicates a mask which when bitwise AND'ed with the corresponding instance of ciapPrefixAddress yields the first IP prefix in this set of IP prefixes.")
_CiapPrefixStatus_Type = RowStatus
_CiapPrefixStatus_Object = MibTableColumn
ciapPrefixStatus = _CiapPrefixStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 4),
    _CiapPrefixStatus_Type()
)
ciapPrefixStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixStatus.setDescription("This object specifies the status of this set of IP prefixes. The following columns must be valid before activating this range of IP addresses: - ciapPrefixStorage - ciapPrefixAssignedLength - ciapPrefixCacheSize - ciapPrefixRecycleDelay - ciapPrefixPriority - ciapPrefixThresholdUnits - ciapPrefixThresholdRising - ciapPrefixThresholdFalling An implementation must allow an EMS/NMS to modify any column when this set of IP prefixes is 'active', including corresponding columns in tables that have a one-to-one or sparse dependent relationship on the ciapPrefixTable. An implementation must document any variation in a corresponding agent capabilities statement.")


class _CiapPrefixStorage_Type(StorageType):
    """Custom type ciapPrefixStorage based on StorageType"""
    defaultValue = 2


_CiapPrefixStorage_Type.__name__ = "StorageType"
_CiapPrefixStorage_Object = MibTableColumn
ciapPrefixStorage = _CiapPrefixStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 5),
    _CiapPrefixStorage_Type()
)
ciapPrefixStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixStorage.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixStorage.setDescription("This object specifies the memory realization of this set of IP prefixes.")
_CiapPrefixAssignedLength_Type = InetAddressPrefixLength
_CiapPrefixAssignedLength_Object = MibTableColumn
ciapPrefixAssignedLength = _CiapPrefixAssignedLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 6),
    _CiapPrefixAssignedLength_Type()
)
ciapPrefixAssignedLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixAssignedLength.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixAssignedLength.setDescription("This object specifies the length of the IP prefix assigned from this set of IP prefixes. The value of this column must be greater than or equal to the length of the first IP prefix in this set of IP prefixes.")


class _CiapPrefixCacheSize_Type(Unsigned32):
    """Custom type ciapPrefixCacheSize based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapPrefixCacheSize_Type.__name__ = "Unsigned32"
_CiapPrefixCacheSize_Object = MibTableColumn
ciapPrefixCacheSize = _CiapPrefixCacheSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 7),
    _CiapPrefixCacheSize_Type()
)
ciapPrefixCacheSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixCacheSize.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixCacheSize.setUnits("IP prefixes")
if mibBuilder.loadTexts:
    ciapPrefixCacheSize.setDescription("This object specifies the size of the IP prefix cache associated with this set of IP prefixes. The IP prefix cache provides a list of IP prefixes most recently returned to this range of IP prefixes. The IP address pool manager always allocates IP prefixes from the IP prefix cache first. If an implementation does not support address caching, then it must report a value of zero for this object and it must not allow write access to this object.")


class _CiapPrefixRecycleDelay_Type(Unsigned32):
    """Custom type ciapPrefixRecycleDelay based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapPrefixRecycleDelay_Type.__name__ = "Unsigned32"
_CiapPrefixRecycleDelay_Object = MibTableColumn
ciapPrefixRecycleDelay = _CiapPrefixRecycleDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 8),
    _CiapPrefixRecycleDelay_Type()
)
ciapPrefixRecycleDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixRecycleDelay.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixRecycleDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    ciapPrefixRecycleDelay.setDescription("This object specifies the time the IP address pool manager holds an IP prefix after its return before making it available for reallocation. Observe that the IP prefixes held by the IP address pool manager are considered in use until actually returned to the pool. If an implementation does not support delayed recycling of IP prefixes, then it must always report a value of zero for this object and it must not allow write access to this object.")


class _CiapPrefixPriority_Type(Unsigned32):
    """Custom type ciapPrefixPriority based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiapPrefixPriority_Type.__name__ = "Unsigned32"
_CiapPrefixPriority_Object = MibTableColumn
ciapPrefixPriority = _CiapPrefixPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 9),
    _CiapPrefixPriority_Type()
)
ciapPrefixPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixPriority.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixPriority.setDescription("This object specifies the relative priority assigned to this set of IP prefixes. The IP address pool manager allocates IP prefixes from sets of IP prefixes based on a set's assigned priority, where higher values specify higher priority.")
_CiapPrefixThresholdUnits_Type = IpAddressPoolThresholdUnits
_CiapPrefixThresholdUnits_Object = MibTableColumn
ciapPrefixThresholdUnits = _CiapPrefixThresholdUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 10),
    _CiapPrefixThresholdUnits_Type()
)
ciapPrefixThresholdUnits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixThresholdUnits.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixThresholdUnits.setDescription("This object specifies the units for the corresponding instances of ciapPrefixThresholdRising and ciapPrefixThresholdFalling. The value of ciapGlobalThresholdUnits.0 specifies the default value for newly created instances of this object.")


class _CiapPrefixThresholdRising_Type(Unsigned32):
    """Custom type ciapPrefixThresholdRising based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapPrefixThresholdRising_Type.__name__ = "Unsigned32"
_CiapPrefixThresholdRising_Object = MibTableColumn
ciapPrefixThresholdRising = _CiapPrefixThresholdRising_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 11),
    _CiapPrefixThresholdRising_Type()
)
ciapPrefixThresholdRising.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixThresholdRising.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixThresholdRising.setDescription("This object specifies the rising threshold for the in-use gauge corresponding to this set of IP prefixes, which must have a value greater than or equal to the value of ciapPrefixThresholdFalling. If this value is '0' and the corresponding instance of ciapPrefixThresholdFalling is '0', then the IP address pool manager does not monitor this set of IP prefixes for threshold crossing events. The value of ciapGlobalThresholdRising.0 specifies the default value for newly created instances of this object. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")


class _CiapPrefixThresholdFalling_Type(Unsigned32):
    """Custom type ciapPrefixThresholdFalling based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapPrefixThresholdFalling_Type.__name__ = "Unsigned32"
_CiapPrefixThresholdFalling_Object = MibTableColumn
ciapPrefixThresholdFalling = _CiapPrefixThresholdFalling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 12),
    _CiapPrefixThresholdFalling_Type()
)
ciapPrefixThresholdFalling.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixThresholdFalling.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixThresholdFalling.setDescription("This object specifies the falling threshold for the in-use gauge corresponding to this set of IP prefixes, which must have a value less than or equal to the corresponding instance of ciapPrefixThresholdRising. If this value is '0' and the corresponding instance of ciapPrefixThresholdRising is '0', then the IP address pool manager does not monitor this set of IP prefixes for threshold crossing events. The value of ciapGlobalThresholdFalling.0 specifies the default value for newly created instances of this object. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")
_CiapPrefixPrefixesInUse_Type = Gauge32
_CiapPrefixPrefixesInUse_Object = MibTableColumn
ciapPrefixPrefixesInUse = _CiapPrefixPrefixesInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 13),
    _CiapPrefixPrefixesInUse_Type()
)
ciapPrefixPrefixesInUse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixPrefixesInUse.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixPrefixesInUse.setUnits("IP prefixes")
if mibBuilder.loadTexts:
    ciapPrefixPrefixesInUse.setDescription("This object indicates the number of IP prefixes allocated from this set of IP prefixes.")
_CiapPrefixPrefixesFree_Type = Gauge32
_CiapPrefixPrefixesFree_Object = MibTableColumn
ciapPrefixPrefixesFree = _CiapPrefixPrefixesFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 6, 1, 14),
    _CiapPrefixPrefixesFree_Type()
)
ciapPrefixPrefixesFree.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciapPrefixPrefixesFree.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixPrefixesFree.setUnits("IP prefixes")
if mibBuilder.loadTexts:
    ciapPrefixPrefixesFree.setDescription("This object indicates the number of available IP prefixes in this set of IP prefixes.")
_CiapPrefixTableChanged_Type = TimeStamp
_CiapPrefixTableChanged_Object = MibScalar
ciapPrefixTableChanged = _CiapPrefixTableChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 2, 7),
    _CiapPrefixTableChanged_Type()
)
ciapPrefixTableChanged.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapPrefixTableChanged.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixTableChanged.setDescription("This object indicates the value of sysUpTime the last time one of the following changes occurred to the ciapPrefixTable: - A row was created and added to the ciapPrefixTable. - A row was removed from the ciapPrefixTable and destroyed. - An instance of an object in the row was modified, including objects contained by the ciapPrefixTable and tables that have a one-to-one or sparse dependent relationship on the ciapPrefixTable.")
_CiapPoolGroups_ObjectIdentity = ObjectIdentity
ciapPoolGroups = _CiapPoolGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3)
)
_CiapPoolGroupIdNext_Type = IpAddrPoolInstanceIdentifierOrZero
_CiapPoolGroupIdNext_Object = MibScalar
ciapPoolGroupIdNext = _CiapPoolGroupIdNext_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 1),
    _CiapPoolGroupIdNext_Type()
)
ciapPoolGroupIdNext.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapPoolGroupIdNext.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupIdNext.setDescription("This object indicates the next available identifier for the creation of a new row in the ciapPoolGroupTable. If no available identifier exists, then this object has the value '0'.")
_CiapPoolGroupTable_Object = MibTable
ciapPoolGroupTable = _CiapPoolGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 2)
)
if mibBuilder.loadTexts:
    ciapPoolGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupTable.setDescription("This table lists the IP address pool groups maintained by the IP address pool manager.")
_CiapPoolGroupEntry_Object = MibTableRow
ciapPoolGroupEntry = _CiapPoolGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 2, 1)
)
ciapPoolGroupEntry.setIndexNames(
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupId"),
)
if mibBuilder.loadTexts:
    ciapPoolGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupEntry.setDescription("An entry describes an IP address pool group. The IP address pool manager creates an IP address pool group and inserts it into the ciapPoolGroupTable when an entity sets the value of an instance of ciapPoolContainedIn to a value that no other IP address pool belongs to. Likewise, the IP address pool manager removes an IP address pool group from the ciapPoolGroupTable and destroys it when no IP address pools belong to it.")
_CiapPoolGroupId_Type = IpAddrPoolInstanceIdentifier
_CiapPoolGroupId_Object = MibTableColumn
ciapPoolGroupId = _CiapPoolGroupId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 2, 1, 1),
    _CiapPoolGroupId_Type()
)
ciapPoolGroupId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciapPoolGroupId.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupId.setDescription("This object uniquely identifies the IP address pool group.")
_CiapPoolGroupName_Type = IpAddressPoolGroupName
_CiapPoolGroupName_Object = MibTableColumn
ciapPoolGroupName = _CiapPoolGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 2, 1, 2),
    _CiapPoolGroupName_Type()
)
ciapPoolGroupName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapPoolGroupName.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupName.setDescription("This object indicates the name assigned to the IP address pool group.")
_CiapPoolGroupThresholdUnits_Type = IpAddressPoolThresholdUnits
_CiapPoolGroupThresholdUnits_Object = MibTableColumn
ciapPoolGroupThresholdUnits = _CiapPoolGroupThresholdUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 2, 1, 3),
    _CiapPoolGroupThresholdUnits_Type()
)
ciapPoolGroupThresholdUnits.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciapPoolGroupThresholdUnits.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupThresholdUnits.setDescription("This object specifies the units for the corresponding instances of ciapPoolGroupThresholdRising and ciapPoolGroupThresholdFalling. The value of ciapGlobalThresholdUnits.0 specifies the default value for newly created instances of this object.")


class _CiapPoolGroupThresholdRising_Type(Unsigned32):
    """Custom type ciapPoolGroupThresholdRising based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapPoolGroupThresholdRising_Type.__name__ = "Unsigned32"
_CiapPoolGroupThresholdRising_Object = MibTableColumn
ciapPoolGroupThresholdRising = _CiapPoolGroupThresholdRising_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 2, 1, 4),
    _CiapPoolGroupThresholdRising_Type()
)
ciapPoolGroupThresholdRising.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciapPoolGroupThresholdRising.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupThresholdRising.setDescription("This object specifies the rising threshold for the in-use gauge corresponding to this IP address pool group, which must have a value greater than or equal to the corresponding instance of ciapPoolGroupThresholdFalling. If this value is '0' and the corresponding instance of ciapPoolGroupThresholdRising is '0', then the IP address pool manager does not monitor this IP address pool group for threshold crossing events. The value of ciapGlobalThresholdRising.0 specifies the default value for newly created instances of this object. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")


class _CiapPoolGroupThresholdFalling_Type(Unsigned32):
    """Custom type ciapPoolGroupThresholdFalling based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapPoolGroupThresholdFalling_Type.__name__ = "Unsigned32"
_CiapPoolGroupThresholdFalling_Object = MibTableColumn
ciapPoolGroupThresholdFalling = _CiapPoolGroupThresholdFalling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 2, 1, 5),
    _CiapPoolGroupThresholdFalling_Type()
)
ciapPoolGroupThresholdFalling.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciapPoolGroupThresholdFalling.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupThresholdFalling.setDescription("This object specifies the falling threshold for the in-use gauge corresponding to this IP address pool group, which must have a value less than or equal to the corresponding instance of ciapPoolGroupThresholdRising. If this value is '0' and the corresponding instance of ciapPoolGroupThresholdFalling is '0', then the IP address pool manager does not monitor this IP address pool group for threshold crossing events. The value of ciapGlobalThresholdFalling.0 specifies the default value for newly created instances of this object. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")
_CiapPoolGroupAddressesInUse_Type = Gauge32
_CiapPoolGroupAddressesInUse_Object = MibTableColumn
ciapPoolGroupAddressesInUse = _CiapPoolGroupAddressesInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 2, 1, 6),
    _CiapPoolGroupAddressesInUse_Type()
)
ciapPoolGroupAddressesInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapPoolGroupAddressesInUse.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupAddressesInUse.setUnits("IP addresses/prefixes")
if mibBuilder.loadTexts:
    ciapPoolGroupAddressesInUse.setDescription("This object indicates the total number of IP addresses or prefixes allocated from IP address pools in this IP address pool group.")
_CiapPoolGroupAddressesFree_Type = Gauge32
_CiapPoolGroupAddressesFree_Object = MibTableColumn
ciapPoolGroupAddressesFree = _CiapPoolGroupAddressesFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 2, 1, 7),
    _CiapPoolGroupAddressesFree_Type()
)
ciapPoolGroupAddressesFree.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapPoolGroupAddressesFree.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupAddressesFree.setUnits("IP addresses/prefixes")
if mibBuilder.loadTexts:
    ciapPoolGroupAddressesFree.setDescription("This object indicates the total number of available IP addresses or prefixes in the IP address pools in this IP address pool group.")
_CiapPoolGroupContainsTable_Object = MibTable
ciapPoolGroupContainsTable = _CiapPoolGroupContainsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 3)
)
if mibBuilder.loadTexts:
    ciapPoolGroupContainsTable.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupContainsTable.setDescription("This table lists the IP address pools contained by each IP address pool group maintained by the IP address pool manager.")
_CiapPoolGroupContainsEntry_Object = MibTableRow
ciapPoolGroupContainsEntry = _CiapPoolGroupContainsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 3, 1)
)
ciapPoolGroupContainsEntry.setIndexNames(
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupId"),
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupContainsId"),
)
if mibBuilder.loadTexts:
    ciapPoolGroupContainsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupContainsEntry.setDescription("An entry identifies a single IP address pool contained by an IP address pool group. The IP address pool manager creates a row in the ciapPoolGroupContainsTable upon creation of a row in the ciapPoolTable. Likewise, the IP address pool manager destroys a row in the ciapPoolGroupContainsTable upon the destruction of a row in the ciapPoolTable.")
_CiapPoolGroupContainsId_Type = IpAddrPoolInstanceIdentifier
_CiapPoolGroupContainsId_Object = MibTableColumn
ciapPoolGroupContainsId = _CiapPoolGroupContainsId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 3, 3, 1, 1),
    _CiapPoolGroupContainsId_Type()
)
ciapPoolGroupContainsId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapPoolGroupContainsId.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupContainsId.setDescription("This object indicates the IP address pool contained by the corresponding IP address pool group.")
_CiapAllocatedAddresses_ObjectIdentity = ObjectIdentity
ciapAllocatedAddresses = _CiapAllocatedAddresses_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 4)
)
_CiapAllocatedAddressTable_Object = MibTable
ciapAllocatedAddressTable = _CiapAllocatedAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ciapAllocatedAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    ciapAllocatedAddressTable.setDescription("This table lists of the IP addresses, IPv4 subnets, and IPv6 prefixes allocated from the IP address pools maintained by the IP address pool manager.")
_CiapAllocatedAddressEntry_Object = MibTableRow
ciapAllocatedAddressEntry = _CiapAllocatedAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 4, 1, 1)
)
ciapAllocatedAddressEntry.setIndexNames(
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolId"),
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapAllocatedAddressType"),
    (0, "CISCO-IP-ADDRESS-POOL-MIB", "ciapAllocatedAddress"),
)
if mibBuilder.loadTexts:
    ciapAllocatedAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciapAllocatedAddressEntry.setDescription("An entry describes a single IP address, IPv4 subnet, or IPv6 prefix allocated from an IP address pool maintained by the IP address pool manager. The IP address pool manager creates a row in the ciapAllocatedAddressTable when it successfully allocates an IP address, IPv4 subnet, or IPv6 prefix from an IP address pool. Likewise, the IP address pool manager destroys a row in the ciapAllocatedAddressTable when it returns an IP address, IPv4 subnet, or IPv6 prefix to the IP address pool that it was previously allocated from.")
_CiapAllocatedAddressType_Type = InetAddressType
_CiapAllocatedAddressType_Object = MibTableColumn
ciapAllocatedAddressType = _CiapAllocatedAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 4, 1, 1, 1),
    _CiapAllocatedAddressType_Type()
)
ciapAllocatedAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciapAllocatedAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ciapAllocatedAddressType.setDescription("This object indicates the type of IP address for the corresponding instance of ciapAllocatedAddress.")


class _CiapAllocatedAddress_Type(InetAddress):
    """Custom type ciapAllocatedAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_CiapAllocatedAddress_Type.__name__ = "InetAddress"
_CiapAllocatedAddress_Object = MibTableColumn
ciapAllocatedAddress = _CiapAllocatedAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 4, 1, 1, 2),
    _CiapAllocatedAddress_Type()
)
ciapAllocatedAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciapAllocatedAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciapAllocatedAddress.setDescription("This object indicates the IP address, IPv4 subnet, or IPv6 prefix allocated from the corresponding IP address pool.")


class _CiapAllocatedAddressMask_Type(InetAddress):
    """Custom type ciapAllocatedAddressMask based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 16),
    )


_CiapAllocatedAddressMask_Type.__name__ = "InetAddress"
_CiapAllocatedAddressMask_Object = MibTableColumn
ciapAllocatedAddressMask = _CiapAllocatedAddressMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 4, 1, 1, 3),
    _CiapAllocatedAddressMask_Type()
)
ciapAllocatedAddressMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciapAllocatedAddressMask.setStatus("current")
if mibBuilder.loadTexts:
    ciapAllocatedAddressMask.setDescription("This object indicates a mask for the corresponding instance of ciapAllocatedAddress. If the value of this column is all 1's, then the corresponding instance of ciapAllocatedAddress denotes an IP address. If the value of this column is not all 1's and the corresponding instance of ciapAllocatedAddressType is 'ipv4', then the corresponding instance of ciapAllocatedAddress denotes an IPv4 subnet when logically ANDed with the value of this column. If the value of this column is not all 1's and the corresponding instance of ciapAllocatedAddressType is 'ipv6', then the corresponding instance of ciapAllocatedAddress denotes an IPv6 prefix when logically ANDed with the value of this column.")
_CiapNotifyData_ObjectIdentity = ObjectIdentity
ciapNotifyData = _CiapNotifyData_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 5)
)
_CiapNotifyResource_Type = RowPointer
_CiapNotifyResource_Object = MibScalar
ciapNotifyResource = _CiapNotifyResource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 5, 1),
    _CiapNotifyResource_Type()
)
ciapNotifyResource.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciapNotifyResource.setStatus("current")
if mibBuilder.loadTexts:
    ciapNotifyResource.setDescription("This object indicates the resource for which the in-use gauge crosses a threshold the last time the system generated a ciapEventThresholdRising or ciapEventThresholdFalling notification. More specifically, this object indicates a row pointer corresponding to the resource, which may be one a row in one of the following tables: - ciapPoolGroupTable to indicate the in-use gauge associated with an IP address pool group has crossed a threshold. - ciapPoolTable to indicate the in-use gauge associated with an IP address pool has crossed a threshold. - ciapRangeTable to indicate the in-use gauge associated with a range of IP addresses has crossed a threshold. - ciapNetworkTable to indicate the in-use gauge associated with a set of IP networks (which includes IPv4 subnets and IPv6 prefixes) has crossed a threshold.")
_CiapNotifyThresholdUnits_Type = IpAddressPoolThresholdUnits
_CiapNotifyThresholdUnits_Object = MibScalar
ciapNotifyThresholdUnits = _CiapNotifyThresholdUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 5, 2),
    _CiapNotifyThresholdUnits_Type()
)
ciapNotifyThresholdUnits.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciapNotifyThresholdUnits.setStatus("current")
if mibBuilder.loadTexts:
    ciapNotifyThresholdUnits.setDescription("This object indicates the units for: 1) ciapNotifyThresholdRising the last time the system generated a ciapEventThresholdRising notification, or 2) ciapNotifyThresholdFalling the last time the system generated a ciapEventThresholdFalling notification.")


class _CiapNotifyThresholdRising_Type(Unsigned32):
    """Custom type ciapNotifyThresholdRising based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapNotifyThresholdRising_Type.__name__ = "Unsigned32"
_CiapNotifyThresholdRising_Object = MibScalar
ciapNotifyThresholdRising = _CiapNotifyThresholdRising_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 5, 3),
    _CiapNotifyThresholdRising_Type()
)
ciapNotifyThresholdRising.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciapNotifyThresholdRising.setStatus("current")
if mibBuilder.loadTexts:
    ciapNotifyThresholdRising.setDescription("This object indicates the rising threshold an in-use gauge crossed the last time the system generated a ciapEventThresholdRising notification.")


class _CiapNotifyThresholdFalling_Type(Unsigned32):
    """Custom type ciapNotifyThresholdFalling based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CiapNotifyThresholdFalling_Type.__name__ = "Unsigned32"
_CiapNotifyThresholdFalling_Object = MibScalar
ciapNotifyThresholdFalling = _CiapNotifyThresholdFalling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 5, 4),
    _CiapNotifyThresholdFalling_Type()
)
ciapNotifyThresholdFalling.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciapNotifyThresholdFalling.setStatus("current")
if mibBuilder.loadTexts:
    ciapNotifyThresholdFalling.setDescription("This object indicates the falling threshold an in-use gauge cross the last time the system generated a ciapEventThresholdFalling notification.")
_CiapNotifyInUse_Type = Gauge32
_CiapNotifyInUse_Object = MibScalar
ciapNotifyInUse = _CiapNotifyInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 5, 5),
    _CiapNotifyInUse_Type()
)
ciapNotifyInUse.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciapNotifyInUse.setStatus("current")
if mibBuilder.loadTexts:
    ciapNotifyInUse.setUnits("IP addresses/prefixes")
if mibBuilder.loadTexts:
    ciapNotifyInUse.setDescription("This object indicates the value of the in-use gauge that crossed a threshold the last time the system generated a ciapEventThresholdRising or ciapEventThresholdFalling notification.")
_CiapNotifyFree_Type = Gauge32
_CiapNotifyFree_Object = MibScalar
ciapNotifyFree = _CiapNotifyFree_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 1, 5, 6),
    _CiapNotifyFree_Type()
)
ciapNotifyFree.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciapNotifyFree.setStatus("current")
if mibBuilder.loadTexts:
    ciapNotifyFree.setUnits("IP addresses/prefixes")
if mibBuilder.loadTexts:
    ciapNotifyFree.setDescription("This object indicates the value of the corresponding free gauge the last time the system generated a ciapThresholdRising or ciapThresholdFalling notification.")
_CiscoIpAddressPoolMIBConform_ObjectIdentity = ObjectIdentity
ciscoIpAddressPoolMIBConform = _CiscoIpAddressPoolMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2)
)
_CiscoIpAddressPoolMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpAddressPoolMIBCompliances = _CiscoIpAddressPoolMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 1)
)
_CiscoIpAddressPoolMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpAddressPoolMIBGroups = _CiscoIpAddressPoolMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 2)
)

# Managed Objects groups

ciapGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 2, 1)
)
ciapGlobalGroup.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapGlobalNotifyEnable"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapGlobalThresholdUnits"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapGlobalThresholdRising"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapGlobalThresholdFalling"))
)
if mibBuilder.loadTexts:
    ciapGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciapGlobalGroup.setDescription("This group contains objects describing data that applies to the IP address pool manager as a whole.")

ciapPoolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 2, 2)
)
ciapPoolGroup.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolIdNext"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolName"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolStatus"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolStorage"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolType"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolContainedIn"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolThresholdUnits"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolThresholdRising"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolThresholdFalling"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolAddressesInUse"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolAddressesFree"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolTableChanged"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapAllocatedAddressMask"))
)
if mibBuilder.loadTexts:
    ciapPoolGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroup.setDescription("This group contains objects describing IP address pools.")

ciapRangeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 2, 3)
)
ciapRangeGroup.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeStatus"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeStorage"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeAddressUpper"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeCacheSize"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeRecycleDelay"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangePriority"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeThresholdUnits"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeThresholdRising"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeThresholdFalling"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeAddressesInUse"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeAddressesFree"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeTableChanged"))
)
if mibBuilder.loadTexts:
    ciapRangeGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciapRangeGroup.setDescription("This group contains objects describing IP addresses comprising an IP address pool.")

ciapPrefixGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 2, 4)
)
ciapPrefixGroup.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixStatus"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixStorage"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixAssignedLength"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixCacheSize"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixRecycleDelay"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixPriority"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixThresholdUnits"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixThresholdRising"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixThresholdFalling"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixPrefixesInUse"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixPrefixesFree"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixTableChanged"))
)
if mibBuilder.loadTexts:
    ciapPrefixGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciapPrefixGroup.setDescription("This group contains objects describing IP prefixes comprising an IP address pool.")

ciapPoolGroupGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 2, 5)
)
ciapPoolGroupGroup.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupIdNext"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupName"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupThresholdUnits"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupThresholdRising"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupThresholdFalling"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupAddressesInUse"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupAddressesFree"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupContainsId"))
)
if mibBuilder.loadTexts:
    ciapPoolGroupGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciapPoolGroupGroup.setDescription("This group contains objects describing IP address pool groups.")

ciapNotifDataGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 2, 6)
)
ciapNotifDataGroup.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyResource"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyThresholdUnits"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyThresholdRising"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyThresholdFalling"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyInUse"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyFree"))
)
if mibBuilder.loadTexts:
    ciapNotifDataGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciapNotifDataGroup.setDescription("This group contains objects describing data conveyed by notifications defined by this MIB module.")


# Notification objects

ciapEventThresholdRising = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 0, 1)
)
ciapEventThresholdRising.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyResource"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyThresholdUnits"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyThresholdRising"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyInUse"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyFree"))
)
if mibBuilder.loadTexts:
    ciapEventThresholdRising.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciapEventThresholdRising.setDescription("The system generates this notification when the IP address pool manager transitions the state of the in-use gauge associated with a resource from 'Off' to 'On'. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")

ciapEventThresholdFalling = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 0, 2)
)
ciapEventThresholdFalling.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyResource"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyThresholdUnits"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyThresholdFalling"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyInUse"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifyFree"))
)
if mibBuilder.loadTexts:
    ciapEventThresholdFalling.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciapEventThresholdFalling.setDescription("The system generates this notification when the IP address pool manager transitions the state of the in-use gauge associated with a resource from 'On' to 'Off'. For more detail, see the description of IP address pool threshold monitoring provided by the descriptive text associated with the MODULE-IDENTITY statement.")


# Notifications groups

ciapNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 2, 7)
)
ciapNotifsGroup.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapEventThresholdRising"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapEventThresholdFalling"))
)
if mibBuilder.loadTexts:
    ciapNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciapNotifsGroup.setDescription("This group contains notifications used to indicate threshold crossing events relating to ranges of IP addresses.")


# Agent capabilities


# Module compliance

ciscoIpAddressPoolCompliance01 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 748, 2, 1, 1)
)
ciscoIpAddressPoolCompliance01.setObjects(
      *(("CISCO-IP-ADDRESS-POOL-MIB", "ciapGlobalGroup"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroup"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapRangeGroup"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPoolGroupGroup"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifDataGroup"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapNotifsGroup"),
        ("CISCO-IP-ADDRESS-POOL-MIB", "ciapPrefixGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpAddressPoolCompliance01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpAddressPoolCompliance01.setDescription("This compliance statement specifies the minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-IP-ADDRESS-POOL-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-ADDRESS-POOL-MIB",
    **{"ciscoIpAddressPoolMIB": ciscoIpAddressPoolMIB,
       "ciscoIpAddressPoolMIBNotifs": ciscoIpAddressPoolMIBNotifs,
       "ciapEventThresholdRising": ciapEventThresholdRising,
       "ciapEventThresholdFalling": ciapEventThresholdFalling,
       "ciscoIpAddressPoolMIBObjects": ciscoIpAddressPoolMIBObjects,
       "ciapGlobal": ciapGlobal,
       "ciapGlobalNotifyEnable": ciapGlobalNotifyEnable,
       "ciapGlobalThresholdUnits": ciapGlobalThresholdUnits,
       "ciapGlobalThresholdRising": ciapGlobalThresholdRising,
       "ciapGlobalThresholdFalling": ciapGlobalThresholdFalling,
       "ciapPools": ciapPools,
       "ciapPoolIdNext": ciapPoolIdNext,
       "ciapPoolTable": ciapPoolTable,
       "ciapPoolEntry": ciapPoolEntry,
       "ciapPoolId": ciapPoolId,
       "ciapPoolStatus": ciapPoolStatus,
       "ciapPoolStorage": ciapPoolStorage,
       "ciapPoolName": ciapPoolName,
       "ciapPoolType": ciapPoolType,
       "ciapPoolContainedIn": ciapPoolContainedIn,
       "ciapPoolThresholdUnits": ciapPoolThresholdUnits,
       "ciapPoolThresholdRising": ciapPoolThresholdRising,
       "ciapPoolThresholdFalling": ciapPoolThresholdFalling,
       "ciapPoolAddressesInUse": ciapPoolAddressesInUse,
       "ciapPoolAddressesFree": ciapPoolAddressesFree,
       "ciapPoolTableChanged": ciapPoolTableChanged,
       "ciapRangeTable": ciapRangeTable,
       "ciapRangeEntry": ciapRangeEntry,
       "ciapRangeAddressType": ciapRangeAddressType,
       "ciapRangeAddressLower": ciapRangeAddressLower,
       "ciapRangeStatus": ciapRangeStatus,
       "ciapRangeStorage": ciapRangeStorage,
       "ciapRangeAddressUpper": ciapRangeAddressUpper,
       "ciapRangeCacheSize": ciapRangeCacheSize,
       "ciapRangeRecycleDelay": ciapRangeRecycleDelay,
       "ciapRangePriority": ciapRangePriority,
       "ciapRangeThresholdUnits": ciapRangeThresholdUnits,
       "ciapRangeThresholdRising": ciapRangeThresholdRising,
       "ciapRangeThresholdFalling": ciapRangeThresholdFalling,
       "ciapRangeAddressesInUse": ciapRangeAddressesInUse,
       "ciapRangeAddressesFree": ciapRangeAddressesFree,
       "ciapRangeTableChanged": ciapRangeTableChanged,
       "ciapPrefixTable": ciapPrefixTable,
       "ciapPrefixEntry": ciapPrefixEntry,
       "ciapPrefixType": ciapPrefixType,
       "ciapPrefixAddress": ciapPrefixAddress,
       "ciapPrefixAddressMask": ciapPrefixAddressMask,
       "ciapPrefixStatus": ciapPrefixStatus,
       "ciapPrefixStorage": ciapPrefixStorage,
       "ciapPrefixAssignedLength": ciapPrefixAssignedLength,
       "ciapPrefixCacheSize": ciapPrefixCacheSize,
       "ciapPrefixRecycleDelay": ciapPrefixRecycleDelay,
       "ciapPrefixPriority": ciapPrefixPriority,
       "ciapPrefixThresholdUnits": ciapPrefixThresholdUnits,
       "ciapPrefixThresholdRising": ciapPrefixThresholdRising,
       "ciapPrefixThresholdFalling": ciapPrefixThresholdFalling,
       "ciapPrefixPrefixesInUse": ciapPrefixPrefixesInUse,
       "ciapPrefixPrefixesFree": ciapPrefixPrefixesFree,
       "ciapPrefixTableChanged": ciapPrefixTableChanged,
       "ciapPoolGroups": ciapPoolGroups,
       "ciapPoolGroupIdNext": ciapPoolGroupIdNext,
       "ciapPoolGroupTable": ciapPoolGroupTable,
       "ciapPoolGroupEntry": ciapPoolGroupEntry,
       "ciapPoolGroupId": ciapPoolGroupId,
       "ciapPoolGroupName": ciapPoolGroupName,
       "ciapPoolGroupThresholdUnits": ciapPoolGroupThresholdUnits,
       "ciapPoolGroupThresholdRising": ciapPoolGroupThresholdRising,
       "ciapPoolGroupThresholdFalling": ciapPoolGroupThresholdFalling,
       "ciapPoolGroupAddressesInUse": ciapPoolGroupAddressesInUse,
       "ciapPoolGroupAddressesFree": ciapPoolGroupAddressesFree,
       "ciapPoolGroupContainsTable": ciapPoolGroupContainsTable,
       "ciapPoolGroupContainsEntry": ciapPoolGroupContainsEntry,
       "ciapPoolGroupContainsId": ciapPoolGroupContainsId,
       "ciapAllocatedAddresses": ciapAllocatedAddresses,
       "ciapAllocatedAddressTable": ciapAllocatedAddressTable,
       "ciapAllocatedAddressEntry": ciapAllocatedAddressEntry,
       "ciapAllocatedAddressType": ciapAllocatedAddressType,
       "ciapAllocatedAddress": ciapAllocatedAddress,
       "ciapAllocatedAddressMask": ciapAllocatedAddressMask,
       "ciapNotifyData": ciapNotifyData,
       "ciapNotifyResource": ciapNotifyResource,
       "ciapNotifyThresholdUnits": ciapNotifyThresholdUnits,
       "ciapNotifyThresholdRising": ciapNotifyThresholdRising,
       "ciapNotifyThresholdFalling": ciapNotifyThresholdFalling,
       "ciapNotifyInUse": ciapNotifyInUse,
       "ciapNotifyFree": ciapNotifyFree,
       "ciscoIpAddressPoolMIBConform": ciscoIpAddressPoolMIBConform,
       "ciscoIpAddressPoolMIBCompliances": ciscoIpAddressPoolMIBCompliances,
       "ciscoIpAddressPoolCompliance01": ciscoIpAddressPoolCompliance01,
       "ciscoIpAddressPoolMIBGroups": ciscoIpAddressPoolMIBGroups,
       "ciapGlobalGroup": ciapGlobalGroup,
       "ciapPoolGroup": ciapPoolGroup,
       "ciapRangeGroup": ciapRangeGroup,
       "ciapPrefixGroup": ciapPrefixGroup,
       "ciapPoolGroupGroup": ciapPoolGroupGroup,
       "ciapNotifDataGroup": ciapNotifDataGroup,
       "ciapNotifsGroup": ciapNotifsGroup}
)
