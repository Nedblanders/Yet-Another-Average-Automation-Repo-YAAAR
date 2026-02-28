# SNMP MIB module (CISCO-COPS-CLIENT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-COPS-CLIENT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:09 2026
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

ciscoCopsClientMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 140)
)
if mibBuilder.loadTexts:
    ciscoCopsClientMIB.setRevisions(
        ("2005-11-14 00:00",
         "2000-06-11 00:00",
         "1999-09-16 00:40")
    )
if mibBuilder.loadTexts:
    ciscoCopsClientMIB.setLastUpdated("200511140000Z")
if mibBuilder.loadTexts:
    ciscoCopsClientMIB.setOrganization("Cisco Systems Inc. ")
if mibBuilder.loadTexts:
    ciscoCopsClientMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wbu@cisco.com, cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCopsClientMIB.setDescription("This MIB module is for configuration & statistic query of Common Open Policy Service(COPS) client feature on the Cisco device. COPS is a simple client/server model for supporting policy control over QoS Signaling Protocols and provisioned QoS resource management. COPS is a simple query and response protocol that can be used to exchange policy information between a policy server (Policy Decision Point or PDP) and its clients (Policy Enforcement Points or PEPs).")


# Types definitions


# TEXTUAL-CONVENTIONS



class CopsRole(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 31),
    )

    if mibBuilder.loadTexts:
        description = "A display string where valid letters are a-z, A-Z, 0-9, ., - and _. Name can not start with an '_'. Policies are assigned to a 'role', and one or more 'roles' are assigned to interfaces, such that an interface takes on the policies indirectly as the policies of the roles assigned to that interface."


class CopsRoleCombination(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "A display string consisting of a set of roles concatenated with '+' characters where the roles are in lexicographic order from minimum to maximum. Policies are assigned to a 'role', and one or more 'roles' are assigned to interfaces, such that an interface takes on the policies indirectly as the policies of the roles assigned to that interface. When one or more roles assigned to an interface, that set of roles is known as a role-combination."


class CopsDomainName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 31),
    )

    if mibBuilder.loadTexts:
        description = "A display string where valid letters are a-z, A-Z, 0-9, ., - and _. Name can not start with an '_'. The COPS domain which a COPS client type belongs to. This is so that a COPS server supporting multiple domains can push the correct set of domain policies to a device."


class CopsClientType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("rsvp", 1),
          ("provisioning", 2))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value for all the supported COPS client type. rsvp(1) Resource Reservation Protocol(RSVP). RSVP is a signaling mechanism that the applications will use to signal parameters to the network, so that network can assign QoS for the application data stream. provisioning(2) Provisioning. A client type for COPS to support policy provisioning. This client type is independent of the type of policy (QoS, VPNs, Security, etc.) and it is based on the concept of PIBs (Policy Information Bases [PIB])."


# MIB Managed Objects in the order of their OIDs

_CcopsMIBObjects_ObjectIdentity = ObjectIdentity
ccopsMIBObjects = _CcopsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1)
)
_CcopsGlobalObjects_ObjectIdentity = ObjectIdentity
ccopsGlobalObjects = _CcopsGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1)
)


class _CcopsServerMax_Type(Unsigned32):
    """Custom type ccopsServerMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcopsServerMax_Type.__name__ = "Unsigned32"
_CcopsServerMax_Object = MibScalar
ccopsServerMax = _CcopsServerMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 1),
    _CcopsServerMax_Type()
)
ccopsServerMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccopsServerMax.setStatus("current")
if mibBuilder.loadTexts:
    ccopsServerMax.setUnits("servers")
if mibBuilder.loadTexts:
    ccopsServerMax.setDescription("Maximum number of configurable COPS servers allowed for each client type. A value of zero indicates no limitation on the number of configurable COPS servers.")
_CcopsMaxRole_Type = Unsigned32
_CcopsMaxRole_Object = MibScalar
ccopsMaxRole = _CcopsMaxRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 2),
    _CcopsMaxRole_Type()
)
ccopsMaxRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccopsMaxRole.setStatus("current")
if mibBuilder.loadTexts:
    ccopsMaxRole.setUnits("roles")
if mibBuilder.loadTexts:
    ccopsMaxRole.setDescription("Indicates the maximum number of roles supported by this device. A value of zero indicates no limitation on the number of roles.")
_CcopsMaxRoleCombination_Type = Unsigned32
_CcopsMaxRoleCombination_Object = MibScalar
ccopsMaxRoleCombination = _CcopsMaxRoleCombination_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 3),
    _CcopsMaxRoleCombination_Type()
)
ccopsMaxRoleCombination.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccopsMaxRoleCombination.setStatus("current")
if mibBuilder.loadTexts:
    ccopsMaxRoleCombination.setUnits("role-combinations")
if mibBuilder.loadTexts:
    ccopsMaxRoleCombination.setDescription("Indicates the maximum number of role-combinations supported by this device. A value of zero indicates no limitation on the number of role-combinations. Each CopsRoleCombination may contain up to ccopsMaxRole roles.")
_CcopsServerConfigTable_Object = MibTable
ccopsServerConfigTable = _CcopsServerConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 4)
)
if mibBuilder.loadTexts:
    ccopsServerConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ccopsServerConfigTable.setDescription("A list of possible COPS servers that the COPS client will try to connect to in order of ccopsServerConfigPriority.")
_CcopsServerConfigEntry_Object = MibTableRow
ccopsServerConfigEntry = _CcopsServerConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 4, 1)
)
ccopsServerConfigEntry.setIndexNames(
    (0, "CISCO-COPS-CLIENT-MIB", "ccopsServerConfigClientType"),
    (1, "CISCO-COPS-CLIENT-MIB", "ccopsServerConfigName"),
)
if mibBuilder.loadTexts:
    ccopsServerConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccopsServerConfigEntry.setDescription("A set of configuration information regarding a single COPS server from the point of view of a COPS client. The entry is created and deleted by using ccopsServerConfigStatus. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Each client type can have its own COPS servers. By creating, deleting or modifying an entry in this table, users can add, delete or modify a COPS server for a particular client type for the device. In order to get policies from COPS server for a client type, user has to create an entry for such client type.")
_CcopsServerConfigClientType_Type = CopsClientType
_CcopsServerConfigClientType_Object = MibTableColumn
ccopsServerConfigClientType = _CcopsServerConfigClientType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 4, 1, 1),
    _CcopsServerConfigClientType_Type()
)
ccopsServerConfigClientType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccopsServerConfigClientType.setStatus("current")
if mibBuilder.loadTexts:
    ccopsServerConfigClientType.setDescription("The type of policies to be retrieved from this server.")


class _CcopsServerConfigName_Type(DisplayString):
    """Custom type ccopsServerConfigName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CcopsServerConfigName_Type.__name__ = "DisplayString"
_CcopsServerConfigName_Object = MibTableColumn
ccopsServerConfigName = _CcopsServerConfigName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 4, 1, 2),
    _CcopsServerConfigName_Type()
)
ccopsServerConfigName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccopsServerConfigName.setStatus("current")
if mibBuilder.loadTexts:
    ccopsServerConfigName.setDescription("The IP address or the hostname of a COPS server. If a hostname is used, it will be resolved to an address prior to each attempt to setup a connection to a PDP. If the PEP cannot resolve the hostname, the connection attempt will fail. Use of IP address values is preferred, except in cases where a hostname must/should be used (e.g. if the PDP has a dynamic address)")


class _CcopsServerConfigPriority_Type(Unsigned32):
    """Custom type ccopsServerConfigPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CcopsServerConfigPriority_Type.__name__ = "Unsigned32"
_CcopsServerConfigPriority_Object = MibTableColumn
ccopsServerConfigPriority = _CcopsServerConfigPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 4, 1, 3),
    _CcopsServerConfigPriority_Type()
)
ccopsServerConfigPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccopsServerConfigPriority.setStatus("current")
if mibBuilder.loadTexts:
    ccopsServerConfigPriority.setReference("Reference Internet Draft, The COPS (Common Open Policy Service) Protocol, PDP Redirect.")
if mibBuilder.loadTexts:
    ccopsServerConfigPriority.setDescription("The priority of this entry relative to other entries. The COPS client will attempt to contact COPS servers for the appropriate Client-Type in the order of their priority values. COPS servers designated by the COPS protocol PDP-Redirect mechanism are always used in preference to any entries in this table. When ccopsServerMax mib object is not zero, the valid value for ccopsServerConfigPriority ranges from zero to ccopsServerMax minus one. When the ccopsServerMax mib object is zero, any valid unsigned value may be used. For servers with different value of ccopsServerConfigPriority, the server with lowest value has highest priority. For servers with same value of ccopsServerConfigPriority and ccopsServerConfigClientType, the relative priority of Servers is determined by a numerical comparison of their IP addresses, with the lowest address having higher priority.")


class _CcopsServerConfigPort_Type(Unsigned32):
    """Custom type ccopsServerConfigPort based on Unsigned32"""
    defaultValue = 3288

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcopsServerConfigPort_Type.__name__ = "Unsigned32"
_CcopsServerConfigPort_Object = MibTableColumn
ccopsServerConfigPort = _CcopsServerConfigPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 4, 1, 4),
    _CcopsServerConfigPort_Type()
)
ccopsServerConfigPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccopsServerConfigPort.setStatus("current")
if mibBuilder.loadTexts:
    ccopsServerConfigPort.setReference("Reference Internet Draft, The COPS (Common Open Policy Service) Protocol, Port number.")
if mibBuilder.loadTexts:
    ccopsServerConfigPort.setDescription("The destination port number to which COPS server messages should be sent. By default the COPS service will be provided on the well-known COPS protocol port number 3288.")
_CcopsServerConfigStatus_Type = RowStatus
_CcopsServerConfigStatus_Object = MibTableColumn
ccopsServerConfigStatus = _CcopsServerConfigStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 4, 1, 5),
    _CcopsServerConfigStatus_Type()
)
ccopsServerConfigStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccopsServerConfigStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccopsServerConfigStatus.setDescription("The status of COPS server configuration for a client type. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Once a row becomes active, value in any other column within such row cannot be modified except by setting ccopsServerConfigStatus to notInService(2) for such row.")


class _CcopsInitialTimeout_Type(Unsigned32):
    """Custom type ccopsInitialTimeout based on Unsigned32"""
    defaultValue = 30

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcopsInitialTimeout_Type.__name__ = "Unsigned32"
_CcopsInitialTimeout_Object = MibScalar
ccopsInitialTimeout = _CcopsInitialTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 5),
    _CcopsInitialTimeout_Type()
)
ccopsInitialTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccopsInitialTimeout.setStatus("current")
if mibBuilder.loadTexts:
    ccopsInitialTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    ccopsInitialTimeout.setDescription("If the device can not connect to the last connected COPS server, it uses this value for the initial retry time-out and then retries to connect after this time-out period. This value is re-used for the first retry after every successful connection. When the device is connecting to COPS server the first time or the last connected COPS server is no longer available, it will attempt to contact COPS servers existing in ccopsServerConfigTable for the appropriate Client-Type in the order of their priority values.")


class _CcopsTimeoutIncrement_Type(Unsigned32):
    """Custom type ccopsTimeoutIncrement based on Unsigned32"""
    defaultValue = 30

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcopsTimeoutIncrement_Type.__name__ = "Unsigned32"
_CcopsTimeoutIncrement_Object = MibScalar
ccopsTimeoutIncrement = _CcopsTimeoutIncrement_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 6),
    _CcopsTimeoutIncrement_Type()
)
ccopsTimeoutIncrement.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccopsTimeoutIncrement.setStatus("current")
if mibBuilder.loadTexts:
    ccopsTimeoutIncrement.setUnits("seconds")
if mibBuilder.loadTexts:
    ccopsTimeoutIncrement.setDescription("On every consecutive failure to connect to all existing COPS server for a client type, the COPS client increases the retry time-out by ccopsTimeoutIncrement but not greater than ccopsTimeoutMax.")


class _CcopsTimeoutMax_Type(Unsigned32):
    """Custom type ccopsTimeoutMax based on Unsigned32"""
    defaultValue = 300

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CcopsTimeoutMax_Type.__name__ = "Unsigned32"
_CcopsTimeoutMax_Object = MibScalar
ccopsTimeoutMax = _CcopsTimeoutMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 7),
    _CcopsTimeoutMax_Type()
)
ccopsTimeoutMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccopsTimeoutMax.setStatus("current")
if mibBuilder.loadTexts:
    ccopsTimeoutMax.setUnits("seconds")
if mibBuilder.loadTexts:
    ccopsTimeoutMax.setDescription("The maximum retry time-out that the COPS client allows. On every consecutive failure to connect to all COPS servers, the COPS client increases the retry time-out up to ccopsTimeoutMax.")
_CcopsDomainTable_Object = MibTable
ccopsDomainTable = _CcopsDomainTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 8)
)
if mibBuilder.loadTexts:
    ccopsDomainTable.setStatus("current")
if mibBuilder.loadTexts:
    ccopsDomainTable.setDescription("A list of COPS domains for each client type supported in the device.")
_CcopsDomainEntry_Object = MibTableRow
ccopsDomainEntry = _CcopsDomainEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 8, 1)
)
ccopsDomainEntry.setIndexNames(
    (0, "CISCO-COPS-CLIENT-MIB", "ccopsDomainClientType"),
)
if mibBuilder.loadTexts:
    ccopsDomainEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccopsDomainEntry.setDescription("A set of domain configuration information regarding a single COPS client type. An entry will exist for each COPS client type which is supported in the device. For each COPS client type supported in the device, a domain name should be specified if the COPS server for that client type has multiple domains defined in its database.")
_CcopsDomainClientType_Type = CopsClientType
_CcopsDomainClientType_Object = MibTableColumn
ccopsDomainClientType = _CcopsDomainClientType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 8, 1, 1),
    _CcopsDomainClientType_Type()
)
ccopsDomainClientType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccopsDomainClientType.setStatus("current")
if mibBuilder.loadTexts:
    ccopsDomainClientType.setDescription("The type of COPS client.")


class _CcopsDomainName_Type(CopsDomainName):
    """Custom type ccopsDomainName based on CopsDomainName"""
    defaultHexValue = ""


_CcopsDomainName_Type.__name__ = "CopsDomainName"
_CcopsDomainName_Object = MibTableColumn
ccopsDomainName = _CcopsDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 8, 1, 2),
    _CcopsDomainName_Type()
)
ccopsDomainName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccopsDomainName.setStatus("current")
if mibBuilder.loadTexts:
    ccopsDomainName.setReference("Reference CISCO-QOS-MIB, qosPolicySource.")
if mibBuilder.loadTexts:
    ccopsDomainName.setDescription("The COPS domain which this client type belongs to. This is so that a COPS server supporting multiple domains can push the correct set of domain policies to this device. Zero length name is default. COPS server have a default set of policies for clients who have zero length domain names. Changing the COPS domain name while qosPolicySource is cops(2) will result in requesting new policies from the cops server and configuring the device with those new policies. The value of ccopsDomainName is ignored if qosPolicySource is local(1).")
_CcopsRoleTable_Object = MibTable
ccopsRoleTable = _CcopsRoleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 9)
)
if mibBuilder.loadTexts:
    ccopsRoleTable.setStatus("current")
if mibBuilder.loadTexts:
    ccopsRoleTable.setDescription("A list of roles. The number of entries is determined by ccopsMaxRole.")
_CcopsRoleEntry_Object = MibTableRow
ccopsRoleEntry = _CcopsRoleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 9, 1)
)
ccopsRoleEntry.setIndexNames(
    (1, "CISCO-COPS-CLIENT-MIB", "ccopsRoleName"),
)
if mibBuilder.loadTexts:
    ccopsRoleEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccopsRoleEntry.setDescription("Entry containing COPS-PR role information. The entry is created, deleted and modified by using ccopsRoleStatus. There is a maximum on the number of roles which may be configured per device. In order to make a role available for interface to construct its role combination, such role must exist in the role table. Deleting a role in ccopsRoleTable also removes that role from all role combinations for all interfaces. Therefore, a particular role can not be added into the role combination for any interface if it is removed from this table.")
_CcopsRoleName_Type = CopsRole
_CcopsRoleName_Object = MibTableColumn
ccopsRoleName = _CcopsRoleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 9, 1, 1),
    _CcopsRoleName_Type()
)
ccopsRoleName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ccopsRoleName.setStatus("current")
if mibBuilder.loadTexts:
    ccopsRoleName.setDescription("The name of the role. Only roles which were defined in COPS server should be used. COPS server will only supply the policies for those roles defined in its database.")
_CcopsRoleStatus_Type = RowStatus
_CcopsRoleStatus_Object = MibTableColumn
ccopsRoleStatus = _CcopsRoleStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 9, 1, 2),
    _CcopsRoleStatus_Type()
)
ccopsRoleStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ccopsRoleStatus.setStatus("current")
if mibBuilder.loadTexts:
    ccopsRoleStatus.setDescription("This object is used to manage creation, deletion and modification of rows in this table. An entry may not exist in the active state unless all objects in the entry have an appropriate value. Once a row becomes active, value in any other column within such row cannot be modified except by setting ccopsRoleStatus to notInService(2) for such row. Deleting a row results in removing this ccopsRoleName from all role combinations in the ccopsIfTable")
_CcopsIfTable_Object = MibTable
ccopsIfTable = _CcopsIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 10)
)
if mibBuilder.loadTexts:
    ccopsIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ccopsIfTable.setDescription("A list of interface entries. An entry will exist for each interface which supports COPS-PR feature.")
_CcopsIfEntry_Object = MibTableRow
ccopsIfEntry = _CcopsIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 10, 1)
)
ccopsIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ccopsIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ccopsIfEntry.setDescription("Entry containing COPS status for a particular interface. By default each interface has no roles. It then has a role combination that is the zero length string. Roles in a role combination for an interface are reported to the PDP by the PEP. An interface may have multiple roles. Adding/deleting roles results in changes to the role combination for an interface. Therefore, a new set of QoS policies will be used for the interface with the new role combination.")
_CcopsIfRoleCombination_Type = CopsRoleCombination
_CcopsIfRoleCombination_Object = MibTableColumn
ccopsIfRoleCombination = _CcopsIfRoleCombination_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 10, 1, 1),
    _CcopsIfRoleCombination_Type()
)
ccopsIfRoleCombination.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ccopsIfRoleCombination.setStatus("current")
if mibBuilder.loadTexts:
    ccopsIfRoleCombination.setDescription("A display string, role combination, that is associated with an interface. This is the administratively-desired role combination which represents roles that are currently set by the administrator for a particular interface in the COPS domain. If copsMaxRoleCombination is one, the new role will be applied to all interfaces which support COPS feature on the device. Agent returns inconsistentValue if this role does not exist in ccopsRoleTable, resourceUnavailable if the role combination exceeds copsMaxRoleCombination in the device, wrongValue if a non-lexicographically-ordered value is written to it. On some platforms, roles may be assigned per port group rather than per port. If multiple ports belong to a port group, the role combination assigned to any of the ports in such group will apply to all ports in the same group. On some platforms, there can be a single role combination for the entire device. The role combination assigned to any of the interfaces will apply to all interfaces which support COPS feature in the device.")
_CcopsRoleConfigSupported_Type = TruthValue
_CcopsRoleConfigSupported_Object = MibScalar
ccopsRoleConfigSupported = _CcopsRoleConfigSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 1, 1, 11),
    _CcopsRoleConfigSupported_Type()
)
ccopsRoleConfigSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ccopsRoleConfigSupported.setStatus("current")
if mibBuilder.loadTexts:
    ccopsRoleConfigSupported.setDescription("Indicates whether this device supports the ccopsMaxRole and ccopsRoleTable, and thereby, whether a role must be present in the ccopsRoleTable before it can be used within a value of ccopsIfRoleCombination.")
_CcopsMIBNotifications_ObjectIdentity = ObjectIdentity
ccopsMIBNotifications = _CcopsMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 2)
)
_CcopsMIBConformance_ObjectIdentity = ObjectIdentity
ccopsMIBConformance = _CcopsMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 3)
)
_CcopsMIBCompliances_ObjectIdentity = ObjectIdentity
ccopsMIBCompliances = _CcopsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 3, 1)
)
_CcopsMIBGroups_ObjectIdentity = ObjectIdentity
ccopsMIBGroups = _CcopsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 3, 2)
)

# Managed Objects groups

ccopsGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 3, 2, 1)
)
ccopsGlobalGroup.setObjects(
      *(("CISCO-COPS-CLIENT-MIB", "ccopsServerMax"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsServerConfigPriority"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsServerConfigPort"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsServerConfigStatus"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsInitialTimeout"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsTimeoutIncrement"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsTimeoutMax"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsDomainName"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsMaxRole"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsMaxRoleCombination"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsRoleStatus"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsIfRoleCombination"))
)
if mibBuilder.loadTexts:
    ccopsGlobalGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ccopsGlobalGroup.setDescription("A collection of objects providing the COPS ability on the device. Devices implementing the COPS client feature should support this group.")

ccopsGlobalGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 3, 2, 2)
)
ccopsGlobalGroupRev2.setObjects(
      *(("CISCO-COPS-CLIENT-MIB", "ccopsServerMax"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsServerConfigPriority"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsServerConfigPort"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsServerConfigStatus"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsInitialTimeout"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsTimeoutIncrement"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsTimeoutMax"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsDomainName"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsMaxRoleCombination"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsIfRoleCombination"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsRoleConfigSupported"))
)
if mibBuilder.loadTexts:
    ccopsGlobalGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    ccopsGlobalGroupRev2.setDescription("A collection of objects providing the COPS ability on the device.")

ccopsRoleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 3, 2, 3)
)
ccopsRoleGroup.setObjects(
      *(("CISCO-COPS-CLIENT-MIB", "ccopsMaxRole"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsRoleStatus"))
)
if mibBuilder.loadTexts:
    ccopsRoleGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccopsRoleGroup.setDescription("A collection of objects which allow an agent to require a limited set of allowed roles be specified, and to reject any role-combination containing any other role.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ccopsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 3, 1, 1)
)
ccopsMIBCompliance.setObjects(
    ("CISCO-COPS-CLIENT-MIB", "ccopsGlobalGroup")
)
if mibBuilder.loadTexts:
    ccopsMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ccopsMIBCompliance.setDescription("The compliance statement for the CISCO-COPS-CLIENT-MIB.")

ccopsMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 140, 3, 1, 2)
)
ccopsMIBComplianceRev2.setObjects(
      *(("CISCO-COPS-CLIENT-MIB", "ccopsGlobalGroupRev2"),
        ("CISCO-COPS-CLIENT-MIB", "ccopsRoleGroup"))
)
if mibBuilder.loadTexts:
    ccopsMIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ccopsMIBComplianceRev2.setDescription("The compliance statement for the CISCO-COPS-CLIENT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-COPS-CLIENT-MIB",
    **{"CopsRole": CopsRole,
       "CopsRoleCombination": CopsRoleCombination,
       "CopsDomainName": CopsDomainName,
       "CopsClientType": CopsClientType,
       "ciscoCopsClientMIB": ciscoCopsClientMIB,
       "ccopsMIBObjects": ccopsMIBObjects,
       "ccopsGlobalObjects": ccopsGlobalObjects,
       "ccopsServerMax": ccopsServerMax,
       "ccopsMaxRole": ccopsMaxRole,
       "ccopsMaxRoleCombination": ccopsMaxRoleCombination,
       "ccopsServerConfigTable": ccopsServerConfigTable,
       "ccopsServerConfigEntry": ccopsServerConfigEntry,
       "ccopsServerConfigClientType": ccopsServerConfigClientType,
       "ccopsServerConfigName": ccopsServerConfigName,
       "ccopsServerConfigPriority": ccopsServerConfigPriority,
       "ccopsServerConfigPort": ccopsServerConfigPort,
       "ccopsServerConfigStatus": ccopsServerConfigStatus,
       "ccopsInitialTimeout": ccopsInitialTimeout,
       "ccopsTimeoutIncrement": ccopsTimeoutIncrement,
       "ccopsTimeoutMax": ccopsTimeoutMax,
       "ccopsDomainTable": ccopsDomainTable,
       "ccopsDomainEntry": ccopsDomainEntry,
       "ccopsDomainClientType": ccopsDomainClientType,
       "ccopsDomainName": ccopsDomainName,
       "ccopsRoleTable": ccopsRoleTable,
       "ccopsRoleEntry": ccopsRoleEntry,
       "ccopsRoleName": ccopsRoleName,
       "ccopsRoleStatus": ccopsRoleStatus,
       "ccopsIfTable": ccopsIfTable,
       "ccopsIfEntry": ccopsIfEntry,
       "ccopsIfRoleCombination": ccopsIfRoleCombination,
       "ccopsRoleConfigSupported": ccopsRoleConfigSupported,
       "ccopsMIBNotifications": ccopsMIBNotifications,
       "ccopsMIBConformance": ccopsMIBConformance,
       "ccopsMIBCompliances": ccopsMIBCompliances,
       "ccopsMIBCompliance": ccopsMIBCompliance,
       "ccopsMIBComplianceRev2": ccopsMIBComplianceRev2,
       "ccopsMIBGroups": ccopsMIBGroups,
       "ccopsGlobalGroup": ccopsGlobalGroup,
       "ccopsGlobalGroupRev2": ccopsGlobalGroupRev2,
       "ccopsRoleGroup": ccopsRoleGroup}
)
