# SNMP MIB module (CISCO-POLICY-GROUP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-POLICY-GROUP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:35 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoPolicyGroupMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 507)
)
if mibBuilder.loadTexts:
    ciscoPolicyGroupMIB.setRevisions(
        ("2006-01-13 16:00",)
    )
if mibBuilder.loadTexts:
    ciscoPolicyGroupMIB.setLastUpdated("200601131600Z")
if mibBuilder.loadTexts:
    ciscoPolicyGroupMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPolicyGroupMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPolicyGroupMIB.setDescription("The MIB module is for configuration of policy and policy group. A policy group can be described as a set of entities identified by IP addresses or other means. Members of a policy group will be subjected to the same policy. In this MIB, user can apply a policy to policy group(s) as well as configure and retrieve the group membership.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CpgPolicyName(TextualConvention, OctetString):
    status = "current"
    displayHint = "128a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )

    if mibBuilder.loadTexts:
        description = "An octet string, preferably in human-readable form, describes the name of a policy."


class CpgPolicyNameOrEmpty(TextualConvention, OctetString):
    status = "current"
    displayHint = "128a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the CpgPolicyName convention. The latter defines a non-empty policy name. This extension permits the additional value of empty string."


class CpgGroupName(TextualConvention, OctetString):
    status = "current"
    displayHint = "128a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 128),
    )

    if mibBuilder.loadTexts:
        description = "An octet string, preferably in human-readable form, describes the name of a policy group."


# MIB Managed Objects in the order of their OIDs

_CiscoPolicyGroupMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoPolicyGroupMIBNotifs = _CiscoPolicyGroupMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 0)
)
_CiscoPolicyGroupMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPolicyGroupMIBObjects = _CiscoPolicyGroupMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1)
)
_CpgGroup_ObjectIdentity = ObjectIdentity
cpgGroup = _CpgGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1)
)
_CpgGroupTable_Object = MibTable
cpgGroupTable = _CpgGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cpgGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupTable.setDescription("A table indicates the policy groups in the device.")
_CpgGroupEntry_Object = MibTableRow
cpgGroupEntry = _CpgGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 1, 1)
)
cpgGroupEntry.setIndexNames(
    (1, "CISCO-POLICY-GROUP-MIB", "cpgGroupName"),
)
if mibBuilder.loadTexts:
    cpgGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupEntry.setDescription("A row instance contains the name of a policy group, the source method which creates this group, the number of IP addresses contained in the group and the status of this instance. A row instance can be created or removed by the system or by setting the appropriate value of the RowStatus object.")
_CpgGroupName_Type = CpgGroupName
_CpgGroupName_Object = MibTableColumn
cpgGroupName = _CpgGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 1, 1, 1),
    _CpgGroupName_Type()
)
cpgGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpgGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupName.setDescription("Indicates the name of a policy group in the device.")


class _CpgGroupSourceType_Type(Integer32):
    """Custom type cpgGroupSourceType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("accessList", 2),
          ("configured", 3))
    )


_CpgGroupSourceType_Type.__name__ = "Integer32"
_CpgGroupSourceType_Object = MibTableColumn
cpgGroupSourceType = _CpgGroupSourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 1, 1, 2),
    _CpgGroupSourceType_Type()
)
cpgGroupSourceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpgGroupSourceType.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupSourceType.setDescription("Indicates the source i.e. the method used to create this group. unknown(1) indicates that the source of this group cannot be identified. accessList(2) indicates that this group is added via the ACL (Access Control List) feature. configured(3) indicates that this group is added via this policy group configuration.")
_CpgGroupIpAddrCount_Type = Unsigned32
_CpgGroupIpAddrCount_Object = MibTableColumn
cpgGroupIpAddrCount = _CpgGroupIpAddrCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 1, 1, 3),
    _CpgGroupIpAddrCount_Type()
)
cpgGroupIpAddrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpgGroupIpAddrCount.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupIpAddrCount.setDescription("Indicates the number of IP address(es) contained in this group. This is the number of entries for this group in the cpgGroupIpTable. The initial value of this object in a row created via cpgGroupRowStatus object is zero.")
_CpgGroupRowStatus_Type = RowStatus
_CpgGroupRowStatus_Object = MibTableColumn
cpgGroupRowStatus = _CpgGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 1, 1, 4),
    _CpgGroupRowStatus_Type()
)
cpgGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpgGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupRowStatus.setDescription("This object is used to manage the creation and deletion of rows in this table.")
_CpgGroupIpTable_Object = MibTable
cpgGroupIpTable = _CpgGroupIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cpgGroupIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupIpTable.setDescription("A table provides management information for policy group and its IP address(es) membership in the device.")
_CpgGroupIpEntry_Object = MibTableRow
cpgGroupIpEntry = _CpgGroupIpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 2, 1)
)
cpgGroupIpEntry.setIndexNames(
    (0, "CISCO-POLICY-GROUP-MIB", "cpgGroupIpGroupName"),
    (0, "CISCO-POLICY-GROUP-MIB", "cpgGroupIpAddrType"),
    (0, "CISCO-POLICY-GROUP-MIB", "cpgGroupIpAddress"),
)
if mibBuilder.loadTexts:
    cpgGroupIpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupIpEntry.setDescription("A row instance contains the IP address mask, source type and its status. A row instance can be created or removed by the system or by setting the appropriate value of its RowStatus object. A row instance is indexed by a group name, type and value of an IP address. The group name index must exist in the cpgGroupTable. If a group name is deleted from cpgGroupTable, entries in this table using this group as an index will also be automatically removed.")
_CpgGroupIpGroupName_Type = CpgGroupName
_CpgGroupIpGroupName_Object = MibTableColumn
cpgGroupIpGroupName = _CpgGroupIpGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 2, 1, 1),
    _CpgGroupIpGroupName_Type()
)
cpgGroupIpGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpgGroupIpGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupIpGroupName.setDescription("Indicates the policy group name. This group should exist in cpgGroupTable.")
_CpgGroupIpAddrType_Type = InetAddressType
_CpgGroupIpAddrType_Object = MibTableColumn
cpgGroupIpAddrType = _CpgGroupIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 2, 1, 2),
    _CpgGroupIpAddrType_Type()
)
cpgGroupIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpgGroupIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupIpAddrType.setDescription("The type of Internet address of a group member.")


class _CpgGroupIpAddress_Type(InetAddress):
    """Custom type cpgGroupIpAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CpgGroupIpAddress_Type.__name__ = "InetAddress"
_CpgGroupIpAddress_Object = MibTableColumn
cpgGroupIpAddress = _CpgGroupIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 2, 1, 3),
    _CpgGroupIpAddress_Type()
)
cpgGroupIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpgGroupIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupIpAddress.setDescription("The Internet address of a group member. The type of this address is determined by the value of the cpgGroupIpAddrType object. The cpgGroupIpAddress may not be empty due to the SIZE restriction.")


class _CpgGroupIpMask_Type(InetAddress):
    """Custom type cpgGroupIpMask based on InetAddress"""
    defaultHexValue = "FFFFFFFF"


_CpgGroupIpMask_Type.__name__ = "InetAddress"
_CpgGroupIpMask_Object = MibTableColumn
cpgGroupIpMask = _CpgGroupIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 2, 1, 4),
    _CpgGroupIpMask_Type()
)
cpgGroupIpMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpgGroupIpMask.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupIpMask.setDescription("Specifies the mask to be logical-ANDed with the IP address denoted in cpgGroupIpAddress object to indicate IP address group membership. The type of this mask is determined by the value of the cpgGroupIpAddrType object. Value of this object can not be modified when the corresponding instance of cpgGroupIpRowStatus is 'active'.")


class _CpgGroupIpSourceType_Type(Integer32):
    """Custom type cpgGroupIpSourceType based on Integer32"""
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
        *(("other", 1),
          ("configured", 2),
          ("dot1x", 3),
          ("nac", 4),
          ("webAuth", 5),
          ("macAuth", 6))
    )


_CpgGroupIpSourceType_Type.__name__ = "Integer32"
_CpgGroupIpSourceType_Object = MibTableColumn
cpgGroupIpSourceType = _CpgGroupIpSourceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 2, 1, 5),
    _CpgGroupIpSourceType_Type()
)
cpgGroupIpSourceType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpgGroupIpSourceType.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupIpSourceType.setDescription("Indicates the source of this IP address. other(1) indicates the source of this IP address is not one of the following types. configured(2) indicates this IP address is configured via this policy group and IP address configuration. dot1x(3) indicates this IP address is added by 802.1x feature. nac(4) indicates this IP address is added by NAC (network admission control) feature. webAuth(5) indicates this IP address is added by Web-Proxy Authentication feature. macAuth(6) indicatest this IP address is added by MAC Authentication Bypass feature.")
_CpgGroupIpRowStatus_Type = RowStatus
_CpgGroupIpRowStatus_Object = MibTableColumn
cpgGroupIpRowStatus = _CpgGroupIpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 1, 2, 1, 6),
    _CpgGroupIpRowStatus_Type()
)
cpgGroupIpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpgGroupIpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpgGroupIpRowStatus.setDescription("This object is used to manage the creation and deletion of rows in this table. Once a row becomes active, values within this row cannot be modified, except by setting this object value to 'notInService' first, or deleting and re-creating it. A conceptual row can be removed by setting this object value to 'destroy' if and only if the value of corresponding instance of cpgGroupIpSourceType is 'configured'.")
_CpgPolicy_ObjectIdentity = ObjectIdentity
cpgPolicy = _CpgPolicy_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2)
)
_CpgPolicyTable_Object = MibTable
cpgPolicyTable = _CpgPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cpgPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cpgPolicyTable.setDescription("A table describes the policies in the device.")
_CpgPolicyEntry_Object = MibTableRow
cpgPolicyEntry = _CpgPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2, 1, 1)
)
cpgPolicyEntry.setIndexNames(
    (1, "CISCO-POLICY-GROUP-MIB", "cpgPolicyName"),
)
if mibBuilder.loadTexts:
    cpgPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpgPolicyEntry.setDescription("A row instance contains the name of a policy in the device.")
_CpgPolicyName_Type = CpgPolicyName
_CpgPolicyName_Object = MibTableColumn
cpgPolicyName = _CpgPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2, 1, 1, 1),
    _CpgPolicyName_Type()
)
cpgPolicyName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpgPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cpgPolicyName.setDescription("Indicates a policy name in the device.")
_CpgPolicyGroupCount_Type = Unsigned32
_CpgPolicyGroupCount_Object = MibTableColumn
cpgPolicyGroupCount = _CpgPolicyGroupCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2, 1, 1, 2),
    _CpgPolicyGroupCount_Type()
)
cpgPolicyGroupCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpgPolicyGroupCount.setStatus("current")
if mibBuilder.loadTexts:
    cpgPolicyGroupCount.setDescription("Indicates the number of policy group(s) associated with this policy. This is the number of entries for this policy in the cpgPolicyGroupTable.")
_CpgPolicyGroupTable_Object = MibTable
cpgPolicyGroupTable = _CpgPolicyGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cpgPolicyGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cpgPolicyGroupTable.setDescription("A table provides the mechanism to configure association between a policy and a policy group. When a policy associates with a policy group, this policy is applied to all the members of the group. A policy can associate with multiple groups and vice versa.")
_CpgPolicyGroupEntry_Object = MibTableRow
cpgPolicyGroupEntry = _CpgPolicyGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2, 2, 1)
)
cpgPolicyGroupEntry.setIndexNames(
    (0, "CISCO-POLICY-GROUP-MIB", "cpgPolicyGroupPolicyName"),
    (1, "CISCO-POLICY-GROUP-MIB", "cpgPolicyGroupGroupName"),
)
if mibBuilder.loadTexts:
    cpgPolicyGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpgPolicyGroupEntry.setDescription("A row instance contains the RowStatus object to configure the association between a policy and a policy group. A row instance can be created or removed by the system or by setting the appropriate value of the RowStatus object. A row instance is indexed by a policy name and a policy group name. The policy name index must exist in cpgPolicyTable. The policy group name index must exist in cpgGroupTable. If a policy group is removed from cpgGroupTable, entries in this table using this group as an index will be automatically removed.")
_CpgPolicyGroupPolicyName_Type = CpgPolicyName
_CpgPolicyGroupPolicyName_Object = MibTableColumn
cpgPolicyGroupPolicyName = _CpgPolicyGroupPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2, 2, 1, 1),
    _CpgPolicyGroupPolicyName_Type()
)
cpgPolicyGroupPolicyName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpgPolicyGroupPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cpgPolicyGroupPolicyName.setDescription("This object indicates the policy name used to associate to the group denoted by cpgPolicyGroupGroupName. This policy must exist in cpgPolicyTable.")
_CpgPolicyGroupGroupName_Type = CpgGroupName
_CpgPolicyGroupGroupName_Object = MibTableColumn
cpgPolicyGroupGroupName = _CpgPolicyGroupGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2, 2, 1, 2),
    _CpgPolicyGroupGroupName_Type()
)
cpgPolicyGroupGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpgPolicyGroupGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cpgPolicyGroupGroupName.setDescription("This object indicates the group name used to associate to the policy denoted by cpgPolicyGroupPolicyName. This group must exist in cpgGroupTable.")
_CpgPolicyGroupRowStatus_Type = RowStatus
_CpgPolicyGroupRowStatus_Object = MibTableColumn
cpgPolicyGroupRowStatus = _CpgPolicyGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 1, 2, 2, 1, 3),
    _CpgPolicyGroupRowStatus_Type()
)
cpgPolicyGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cpgPolicyGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpgPolicyGroupRowStatus.setDescription("This object is used to manage the creation and deletion of rows in this table.")
_CiscoPolicyGroupMIBConformance_ObjectIdentity = ObjectIdentity
ciscoPolicyGroupMIBConformance = _CiscoPolicyGroupMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 2)
)
_CiscoPolicyGroupMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPolicyGroupMIBCompliances = _CiscoPolicyGroupMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 2, 1)
)
_CiscoPolicyGroupMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPolicyGroupMIBGroups = _CiscoPolicyGroupMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 2, 2)
)

# Managed Objects groups

ciscoCpgGroupInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 2, 2, 1)
)
ciscoCpgGroupInfoGroup.setObjects(
      *(("CISCO-POLICY-GROUP-MIB", "cpgGroupSourceType"),
        ("CISCO-POLICY-GROUP-MIB", "cpgGroupIpAddrCount"),
        ("CISCO-POLICY-GROUP-MIB", "cpgGroupRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoCpgGroupInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCpgGroupInfoGroup.setDescription("A collection of objects which provides information on policy groups in the device.")

ciscoCpgGroupIpInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 2, 2, 2)
)
ciscoCpgGroupIpInfoGroup.setObjects(
      *(("CISCO-POLICY-GROUP-MIB", "cpgGroupIpMask"),
        ("CISCO-POLICY-GROUP-MIB", "cpgGroupIpSourceType"),
        ("CISCO-POLICY-GROUP-MIB", "cpgGroupIpRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoCpgGroupIpInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCpgGroupIpInfoGroup.setDescription("A collection of objects which provides information on policy group and IP addresses membership.")

ciscoCpgPolicyInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 2, 2, 3)
)
ciscoCpgPolicyInfoGroup.setObjects(
    ("CISCO-POLICY-GROUP-MIB", "cpgPolicyGroupCount")
)
if mibBuilder.loadTexts:
    ciscoCpgPolicyInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCpgPolicyInfoGroup.setDescription("A collection of objects which provides the policies data in the device.")

ciscoCpgPolicyGroupInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 2, 2, 4)
)
ciscoCpgPolicyGroupInfoGroup.setObjects(
    ("CISCO-POLICY-GROUP-MIB", "cpgPolicyGroupRowStatus")
)
if mibBuilder.loadTexts:
    ciscoCpgPolicyGroupInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCpgPolicyGroupInfoGroup.setDescription("A collection of object which provides information on group and policy association.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoPolicyGroupMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 507, 2, 1, 1)
)
ciscoPolicyGroupMIBCompliance.setObjects(
      *(("CISCO-POLICY-GROUP-MIB", "ciscoCpgPolicyInfoGroup"),
        ("CISCO-POLICY-GROUP-MIB", "ciscoCpgGroupInfoGroup"),
        ("CISCO-POLICY-GROUP-MIB", "ciscoCpgGroupIpInfoGroup"),
        ("CISCO-POLICY-GROUP-MIB", "ciscoCpgPolicyGroupInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoPolicyGroupMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPolicyGroupMIBCompliance.setDescription("The compliance statement for the CISCO-POLICY-GROUP-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-POLICY-GROUP-MIB",
    **{"CpgPolicyName": CpgPolicyName,
       "CpgPolicyNameOrEmpty": CpgPolicyNameOrEmpty,
       "CpgGroupName": CpgGroupName,
       "ciscoPolicyGroupMIB": ciscoPolicyGroupMIB,
       "ciscoPolicyGroupMIBNotifs": ciscoPolicyGroupMIBNotifs,
       "ciscoPolicyGroupMIBObjects": ciscoPolicyGroupMIBObjects,
       "cpgGroup": cpgGroup,
       "cpgGroupTable": cpgGroupTable,
       "cpgGroupEntry": cpgGroupEntry,
       "cpgGroupName": cpgGroupName,
       "cpgGroupSourceType": cpgGroupSourceType,
       "cpgGroupIpAddrCount": cpgGroupIpAddrCount,
       "cpgGroupRowStatus": cpgGroupRowStatus,
       "cpgGroupIpTable": cpgGroupIpTable,
       "cpgGroupIpEntry": cpgGroupIpEntry,
       "cpgGroupIpGroupName": cpgGroupIpGroupName,
       "cpgGroupIpAddrType": cpgGroupIpAddrType,
       "cpgGroupIpAddress": cpgGroupIpAddress,
       "cpgGroupIpMask": cpgGroupIpMask,
       "cpgGroupIpSourceType": cpgGroupIpSourceType,
       "cpgGroupIpRowStatus": cpgGroupIpRowStatus,
       "cpgPolicy": cpgPolicy,
       "cpgPolicyTable": cpgPolicyTable,
       "cpgPolicyEntry": cpgPolicyEntry,
       "cpgPolicyName": cpgPolicyName,
       "cpgPolicyGroupCount": cpgPolicyGroupCount,
       "cpgPolicyGroupTable": cpgPolicyGroupTable,
       "cpgPolicyGroupEntry": cpgPolicyGroupEntry,
       "cpgPolicyGroupPolicyName": cpgPolicyGroupPolicyName,
       "cpgPolicyGroupGroupName": cpgPolicyGroupGroupName,
       "cpgPolicyGroupRowStatus": cpgPolicyGroupRowStatus,
       "ciscoPolicyGroupMIBConformance": ciscoPolicyGroupMIBConformance,
       "ciscoPolicyGroupMIBCompliances": ciscoPolicyGroupMIBCompliances,
       "ciscoPolicyGroupMIBCompliance": ciscoPolicyGroupMIBCompliance,
       "ciscoPolicyGroupMIBGroups": ciscoPolicyGroupMIBGroups,
       "ciscoCpgGroupInfoGroup": ciscoCpgGroupInfoGroup,
       "ciscoCpgGroupIpInfoGroup": ciscoCpgGroupIpInfoGroup,
       "ciscoCpgPolicyInfoGroup": ciscoCpgPolicyInfoGroup,
       "ciscoCpgPolicyGroupInfoGroup": ciscoCpgPolicyGroupInfoGroup}
)
