# SNMP MIB module (CISCO-COMMON-ROLES-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-COMMON-ROLES-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:29 2026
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

ciscoCommonRolesMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 361)
)
if mibBuilder.loadTexts:
    ciscoCommonRolesMIB.setRevisions(
        ("2008-02-15 00:00",
         "2003-09-15 00:00",
         "2003-06-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCommonRolesMIB.setLastUpdated("200802150000Z")
if mibBuilder.loadTexts:
    ciscoCommonRolesMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoCommonRolesMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoCommonRolesMIB.setDescription("MIB module for managing the common roles between access methods like Command Line Interface (CLI), SNMP and XML interfaces. Every user on a device is associated with a role. A user role defines access rights afforded to the users that belog to this role. A role specifies which commands/operations a user is able to perform on what information. SNMP uses VACM (View-based Access Control Model) group to define access rights. Both SNMPv1/v2c community and SNMPv3 user have to belong to a group in order to access information. CLI uses proprietary mechanisms to define the access rights. Most of them depend on the underlying operating system. Groups created from SNMP are not same as the roles created from CLI unless they are synchronized. In addition to this, views make up the roles in VACM where was some kind of internal rules make the roles in the CLI. This MIB describes a framework in which a role defined independent of access methods. It is up to the the particular access method to convert this framework information into the native information. For example, SNMP needs to convert common role framework to VACM. Note that this framework could be also used for any other access methods other than SNMP and CLI. The framework needs a list of features and list of operations they can support. Features provide the data context and are system dependent. Operations are the actions that can be done on the data. The role are defined in terms of rules. Rules are essentially access rights which specify if a certain operation on a feature is permitted or not. An extension to this MIB module has been defined in CISCO-COMMON-ROLES-EXT-MIB to provide support for a framework which has compound features, i.e., features defined as group of other features, and also to provide another option for how a user's access can be restricted.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CommonRoleOperation(TextualConvention, Integer32):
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
        *(("clear", 1),
          ("config", 2),
          ("debug", 3),
          ("show", 4),
          ("exec", 5))
    )

    if mibBuilder.loadTexts:
        description = "Operations allowed for a common role. clear - Clear operation config - Config/Set operation debug - Debug operation show - Show/Get operation exec - Exec/Set Operation Note that if an operation is not supported by an access method, then it does not apply to that access method."


# MIB Managed Objects in the order of their OIDs

_CiscoCommonRolesNotifications_ObjectIdentity = ObjectIdentity
ciscoCommonRolesNotifications = _CiscoCommonRolesNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 0)
)
_CiscoCommonRolesMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCommonRolesMIBObjects = _CiscoCommonRolesMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1)
)
_CcrInfo_ObjectIdentity = ObjectIdentity
ccrInfo = _CcrInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1)
)
_CommonRoleFeatureTable_Object = MibTable
commonRoleFeatureTable = _CommonRoleFeatureTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1, 1)
)
if mibBuilder.loadTexts:
    commonRoleFeatureTable.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleFeatureTable.setDescription("This table lists all the features and the operations supported by the features on the system.")
_CommonRoleFeatureEntry_Object = MibTableRow
commonRoleFeatureEntry = _CommonRoleFeatureEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1, 1, 1)
)
commonRoleFeatureEntry.setIndexNames(
    (0, "CISCO-COMMON-ROLES-MIB", "commonRoleFeatureIndex"),
)
if mibBuilder.loadTexts:
    commonRoleFeatureEntry.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleFeatureEntry.setDescription("An entry (conceptual row) in the commonRoleFeatureTable containing information about features and the operations supported by each of the features.")


class _CommonRoleFeatureIndex_Type(Unsigned32):
    """Custom type commonRoleFeatureIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CommonRoleFeatureIndex_Type.__name__ = "Unsigned32"
_CommonRoleFeatureIndex_Object = MibTableColumn
commonRoleFeatureIndex = _CommonRoleFeatureIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1, 1, 1, 1),
    _CommonRoleFeatureIndex_Type()
)
commonRoleFeatureIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    commonRoleFeatureIndex.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleFeatureIndex.setDescription("An arbitrary index for this entry.")


class _CommonRoleFeatureName_Type(SnmpAdminString):
    """Custom type commonRoleFeatureName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CommonRoleFeatureName_Type.__name__ = "SnmpAdminString"
_CommonRoleFeatureName_Object = MibTableColumn
commonRoleFeatureName = _CommonRoleFeatureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1, 1, 1, 2),
    _CommonRoleFeatureName_Type()
)
commonRoleFeatureName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    commonRoleFeatureName.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleFeatureName.setDescription("Name of the feature. For example, strings like 'ip', 'snmp-server' and 'vsan' are valid feature names.")
_CommonRoleFeatureOperation_Type = CommonRoleOperation
_CommonRoleFeatureOperation_Object = MibTableColumn
commonRoleFeatureOperation = _CommonRoleFeatureOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1, 1, 1, 3),
    _CommonRoleFeatureOperation_Type()
)
commonRoleFeatureOperation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    commonRoleFeatureOperation.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleFeatureOperation.setDescription("The operation associated with this feature.")
_CommonRoleSupportedOperTable_Object = MibTable
commonRoleSupportedOperTable = _CommonRoleSupportedOperTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1, 2)
)
if mibBuilder.loadTexts:
    commonRoleSupportedOperTable.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleSupportedOperTable.setDescription("This table lists all the access methods supported on device and the operations supported by each of the access methods. The operations listed in CommonRoleOperation may not be supported by all the access methods. For example, suppose that in the future, a new operation 'create' is added to CommonRoleOperation. CLI may not support it; but may be supported by XML. So this operation would not apply to CLI. This table captures the supported operations for each of the access methods.")
_CommonRoleSupportedOperEntry_Object = MibTableRow
commonRoleSupportedOperEntry = _CommonRoleSupportedOperEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1, 2, 1)
)
commonRoleSupportedOperEntry.setIndexNames(
    (0, "CISCO-COMMON-ROLES-MIB", "commonRoleAccessMethod"),
)
if mibBuilder.loadTexts:
    commonRoleSupportedOperEntry.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleSupportedOperEntry.setDescription("An entry (conceptual row) in the commonRoleSupportedOperTable which lists the operations supported by the local device for a particular access method.")


class _CommonRoleAccessMethod_Type(Integer32):
    """Custom type commonRoleAccessMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cli", 1),
          ("snmp", 2))
    )


_CommonRoleAccessMethod_Type.__name__ = "Integer32"
_CommonRoleAccessMethod_Object = MibTableColumn
commonRoleAccessMethod = _CommonRoleAccessMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1, 2, 1, 1),
    _CommonRoleAccessMethod_Type()
)
commonRoleAccessMethod.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    commonRoleAccessMethod.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleAccessMethod.setDescription("Access method supported on this system.")


class _CommonRoleSupportedOperation_Type(Bits):
    """Custom type commonRoleSupportedOperation based on Bits"""
    namedValues = NamedValues(
        *(("clear", 0),
          ("config", 1),
          ("debug", 2),
          ("show", 3),
          ("exec", 4),
          ("read", 5),
          ("readWrite", 6))
    )

_CommonRoleSupportedOperation_Type.__name__ = "Bits"
_CommonRoleSupportedOperation_Object = MibTableColumn
commonRoleSupportedOperation = _CommonRoleSupportedOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 1, 2, 1, 2),
    _CommonRoleSupportedOperation_Type()
)
commonRoleSupportedOperation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    commonRoleSupportedOperation.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleSupportedOperation.setDescription("Operations supported by the access method. clear - Clear operation config - Config/Set operation debug - Debug operation show - Show/Get operation exec - Exec/Set Operation read - Read operation readWrite - Read/Write operation .")
_CcrRoleConfig_ObjectIdentity = ObjectIdentity
ccrRoleConfig = _CcrRoleConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2)
)


class _CommonRoleMaxRoles_Type(Unsigned32):
    """Custom type commonRoleMaxRoles based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CommonRoleMaxRoles_Type.__name__ = "Unsigned32"
_CommonRoleMaxRoles_Object = MibScalar
commonRoleMaxRoles = _CommonRoleMaxRoles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2, 1),
    _CommonRoleMaxRoles_Type()
)
commonRoleMaxRoles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    commonRoleMaxRoles.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleMaxRoles.setDescription("Maximum number of common roles that can be configured this device. i.e., the maximum number of entries in the commonRoleTable.")
_CommonRoleTable_Object = MibTable
commonRoleTable = _CommonRoleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2, 2)
)
if mibBuilder.loadTexts:
    commonRoleTable.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleTable.setDescription("This table lists all the common roles configured on this device.Common roles are the user roles which are common across SNMP and CLI.")
_CommonRoleEntry_Object = MibTableRow
commonRoleEntry = _CommonRoleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2, 2, 1)
)
commonRoleEntry.setIndexNames(
    (0, "CISCO-COMMON-ROLES-MIB", "commonRoleName"),
)
if mibBuilder.loadTexts:
    commonRoleEntry.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleEntry.setDescription("An entry (conceptual row) in the commonRoleTable.")


class _CommonRoleName_Type(SnmpAdminString):
    """Custom type commonRoleName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 16),
    )


_CommonRoleName_Type.__name__ = "SnmpAdminString"
_CommonRoleName_Object = MibTableColumn
commonRoleName = _CommonRoleName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2, 2, 1, 1),
    _CommonRoleName_Type()
)
commonRoleName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    commonRoleName.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleName.setDescription("Name of the common role.")


class _CommonRoleDescription_Type(SnmpAdminString):
    """Custom type commonRoleDescription based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CommonRoleDescription_Type.__name__ = "SnmpAdminString"
_CommonRoleDescription_Object = MibTableColumn
commonRoleDescription = _CommonRoleDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2, 2, 1, 2),
    _CommonRoleDescription_Type()
)
commonRoleDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    commonRoleDescription.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleDescription.setDescription("Description of the common role.")


class _CommonRoleScopeRestriction_Type(Integer32):
    """Custom type commonRoleScopeRestriction based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("vsan", 2))
    )


_CommonRoleScopeRestriction_Type.__name__ = "Integer32"
_CommonRoleScopeRestriction_Object = MibTableColumn
commonRoleScopeRestriction = _CommonRoleScopeRestriction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2, 2, 1, 3),
    _CommonRoleScopeRestriction_Type()
)
commonRoleScopeRestriction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    commonRoleScopeRestriction.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleScopeRestriction.setDescription("This object indicates if there is a scope restriction for this role. If the value of this object is 'none', then there no scope restriction. If it is 'vsan', the two objects commonRoleScope1 and commonRoleScope2 provide the list of Virtual Storage Area Networks (VSANs) which this role can access. The object commonRoleScope1 provides list of VSANs from 0 through 2047 and commonRoleScope2 provides from 2048 through 4095. Each octet within the value of the the two objects specifies a set of eight VSANs. The first octet specifies VSANs 0 through 7 for commonRoleScope1 and VSANs 2048 through 2054 for commonRoleScope2. Similarly, the second octet specifies VSANs 8 through 15 and VSANs 2055 through 2062 for commonRoleScope2, etc. Within each octet, the most significant bit represents the lowest numbered VSAN, and the least significant bit represents the highest numbered VSAN. Thus, each VSAN, is represented by a single bit within the value of this object. A role can access a VSAN if and only if that bit has a value of '1'. If these objects have a value which are less than 256 bytes long, then the VSANs which are not represented are not considered to be in these list. If both the scope objects are zero-length strings, then this role can not access any VSANs if this object is `vsan'. The role can access all the VSANs if the this object is 'none'. Also, both commonRoleScope1 and commonRoleScope2 are invalid if this object is 'none'. Other means of restricting the scope of a role can be defined in the future by extending this object with additional enumerations. Each such addition will define the restriction and any parameters it might have, which might or might not be specified via the corresponding values of commonRoleScope1 and commonRoleScope2.")


class _CommonRoleScope1_Type(OctetString):
    """Custom type commonRoleScope1 based on OctetString"""
    defaultHexValue = ""


_CommonRoleScope1_Type.__name__ = "OctetString"
_CommonRoleScope1_Object = MibTableColumn
commonRoleScope1 = _CommonRoleScope1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2, 2, 1, 4),
    _CommonRoleScope1_Type()
)
commonRoleScope1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    commonRoleScope1.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleScope1.setDescription("This object provides the scope for the role. The actual meaning of this object depends the value of commonRoleScopeRestriction and is defined in that object.")


class _CommonRoleScope2_Type(OctetString):
    """Custom type commonRoleScope2 based on OctetString"""
    defaultHexValue = ""


_CommonRoleScope2_Type.__name__ = "OctetString"
_CommonRoleScope2_Object = MibTableColumn
commonRoleScope2 = _CommonRoleScope2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2, 2, 1, 5),
    _CommonRoleScope2_Type()
)
commonRoleScope2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    commonRoleScope2.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleScope2.setDescription("This object provides the scope for the role. The actual meaning of this object depends the value of commonRoleScopeRestriction and is defined in that object.")
_CommonRoleRowStatus_Type = RowStatus
_CommonRoleRowStatus_Object = MibTableColumn
commonRoleRowStatus = _CommonRoleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 2, 2, 1, 6),
    _CommonRoleRowStatus_Type()
)
commonRoleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    commonRoleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleRowStatus.setDescription("Status of this role.")
_CcrRuleConfig_ObjectIdentity = ObjectIdentity
ccrRuleConfig = _CcrRuleConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 3)
)


class _CommonRoleMaxRulesPerRole_Type(Unsigned32):
    """Custom type commonRoleMaxRulesPerRole based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CommonRoleMaxRulesPerRole_Type.__name__ = "Unsigned32"
_CommonRoleMaxRulesPerRole_Object = MibScalar
commonRoleMaxRulesPerRole = _CommonRoleMaxRulesPerRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 3, 1),
    _CommonRoleMaxRulesPerRole_Type()
)
commonRoleMaxRulesPerRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    commonRoleMaxRulesPerRole.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleMaxRulesPerRole.setDescription("Maximum number of rules that can be configured for a role.")
_CommonRoleRuleTable_Object = MibTable
commonRoleRuleTable = _CommonRoleRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 3, 2)
)
if mibBuilder.loadTexts:
    commonRoleRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleRuleTable.setDescription("This table lists all the rules configured for roles defined in the commonRoleTable. Each rule defines a feature and related access-level which provides either permit or deny access to the feature information. Entries in this table are also created/deleted using commonRoleRuleRowStatus. A row in this table cannot be made 'active' until a value is explicitly provided for that row's instances of following objects : - commonRoleRuleOperation Also, the following objects cannot be modified when 'commonRoleRuleRowStatus' is 'active' : - commonRoleRuleFeatureName - commonRoleRuleOperation - commonRoleRuleOperPermitted To modify the above objects, the entry must be deleted and re-created with new value of above objects.")
_CommonRoleRuleEntry_Object = MibTableRow
commonRoleRuleEntry = _CommonRoleRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 3, 2, 1)
)
commonRoleRuleEntry.setIndexNames(
    (0, "CISCO-COMMON-ROLES-MIB", "commonRoleName"),
    (0, "CISCO-COMMON-ROLES-MIB", "commonRoleRuleIndex"),
)
if mibBuilder.loadTexts:
    commonRoleRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleRuleEntry.setDescription("An entry (conceptual row) in the commonRoleRuleTable.")


class _CommonRoleRuleIndex_Type(Unsigned32):
    """Custom type commonRoleRuleIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CommonRoleRuleIndex_Type.__name__ = "Unsigned32"
_CommonRoleRuleIndex_Object = MibTableColumn
commonRoleRuleIndex = _CommonRoleRuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 3, 2, 1, 1),
    _CommonRoleRuleIndex_Type()
)
commonRoleRuleIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    commonRoleRuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleRuleIndex.setDescription("A sequential number starting from 1, and less than or equal to commonRoleMaxRulesPerRole, which identifies a rule.")


class _CommonRoleRuleFeatureName_Type(SnmpAdminString):
    """Custom type commonRoleRuleFeatureName based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CommonRoleRuleFeatureName_Type.__name__ = "SnmpAdminString"
_CommonRoleRuleFeatureName_Object = MibTableColumn
commonRoleRuleFeatureName = _CommonRoleRuleFeatureName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 3, 2, 1, 2),
    _CommonRoleRuleFeatureName_Type()
)
commonRoleRuleFeatureName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    commonRoleRuleFeatureName.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleRuleFeatureName.setDescription("Name of the feature. If this is a zero-length string, then this rule applies to all the features supported on the system as enumerated in commonRoleFeatureTable.")
_CommonRoleRuleOperation_Type = CommonRoleOperation
_CommonRoleRuleOperation_Object = MibTableColumn
commonRoleRuleOperation = _CommonRoleRuleOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 3, 2, 1, 3),
    _CommonRoleRuleOperation_Type()
)
commonRoleRuleOperation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    commonRoleRuleOperation.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleRuleOperation.setDescription("The operation permitted for this rule.")


class _CommonRoleRuleOperPermitted_Type(TruthValue):
    """Custom type commonRoleRuleOperPermitted based on TruthValue"""
    defaultValue = 1


_CommonRoleRuleOperPermitted_Type.__name__ = "TruthValue"
_CommonRoleRuleOperPermitted_Object = MibTableColumn
commonRoleRuleOperPermitted = _CommonRoleRuleOperPermitted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 3, 2, 1, 4),
    _CommonRoleRuleOperPermitted_Type()
)
commonRoleRuleOperPermitted.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    commonRoleRuleOperPermitted.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleRuleOperPermitted.setDescription("This object tells if the operation `commonRoleRuleOperation' is permitted on the feature `commonRoleFeatureName'. The operation is permitted if the value of this object is `true'. If the value of the object is 'false', the operation is not permitted.")
_CommonRoleRuleRowStatus_Type = RowStatus
_CommonRoleRuleRowStatus_Object = MibTableColumn
commonRoleRuleRowStatus = _CommonRoleRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 1, 3, 2, 1, 5),
    _CommonRoleRuleRowStatus_Type()
)
commonRoleRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    commonRoleRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    commonRoleRuleRowStatus.setDescription("Status of this rule.")
_CiscoCommonRolesMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCommonRolesMIBConformance = _CiscoCommonRolesMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 2)
)
_CiscoCommonRolesMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCommonRolesMIBCompliances = _CiscoCommonRolesMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 2, 1)
)
_CiscoCommonRolesMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCommonRolesMIBGroups = _CiscoCommonRolesMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 2, 2)
)

# Managed Objects groups

ccrmConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 2, 2, 1)
)
ccrmConfigurationGroup.setObjects(
      *(("CISCO-COMMON-ROLES-MIB", "commonRoleFeatureName"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleFeatureOperation"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleSupportedOperation"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleMaxRoles"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleDescription"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleScopeRestriction"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleScope1"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleScope2"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleRowStatus"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleMaxRulesPerRole"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleRuleFeatureName"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleRuleOperation"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleRuleOperPermitted"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleRuleRowStatus"))
)
if mibBuilder.loadTexts:
    ccrmConfigurationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrmConfigurationGroup.setDescription("A collection of objects for Common Roles configuration.")

ccrmConfigurationExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 2, 2, 2)
)
ccrmConfigurationExtGroup.setObjects(
      *(("CISCO-COMMON-ROLES-MIB", "commonRoleMaxRoles"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleSupportedOperation"),
        ("CISCO-COMMON-ROLES-MIB", "commonRoleMaxRulesPerRole"))
)
if mibBuilder.loadTexts:
    ccrmConfigurationExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    ccrmConfigurationExtGroup.setDescription("A collection of objects for Common Roles configuration that need to be implemented by a device when the device implements the CISCO-COMMON-ROLES-EXT-MIB.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCommonRolesMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 2, 1, 1)
)
ciscoCommonRolesMIBCompliance.setObjects(
    ("CISCO-COMMON-ROLES-MIB", "ccrmConfigurationGroup")
)
if mibBuilder.loadTexts:
    ciscoCommonRolesMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCommonRolesMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-COMMON-ROLES-MIB (but not the CISCO-COMMON-ROLES-EXT-MIB).")

ciscoCommonRolesExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 361, 2, 1, 2)
)
ciscoCommonRolesExtMIBCompliance.setObjects(
    ("CISCO-COMMON-ROLES-MIB", "ccrmConfigurationExtGroup")
)
if mibBuilder.loadTexts:
    ciscoCommonRolesExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCommonRolesExtMIBCompliance.setDescription("The compliance statement for entities that implement the CISCO-COMMON-ROLES-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-COMMON-ROLES-MIB",
    **{"CommonRoleOperation": CommonRoleOperation,
       "ciscoCommonRolesMIB": ciscoCommonRolesMIB,
       "ciscoCommonRolesNotifications": ciscoCommonRolesNotifications,
       "ciscoCommonRolesMIBObjects": ciscoCommonRolesMIBObjects,
       "ccrInfo": ccrInfo,
       "commonRoleFeatureTable": commonRoleFeatureTable,
       "commonRoleFeatureEntry": commonRoleFeatureEntry,
       "commonRoleFeatureIndex": commonRoleFeatureIndex,
       "commonRoleFeatureName": commonRoleFeatureName,
       "commonRoleFeatureOperation": commonRoleFeatureOperation,
       "commonRoleSupportedOperTable": commonRoleSupportedOperTable,
       "commonRoleSupportedOperEntry": commonRoleSupportedOperEntry,
       "commonRoleAccessMethod": commonRoleAccessMethod,
       "commonRoleSupportedOperation": commonRoleSupportedOperation,
       "ccrRoleConfig": ccrRoleConfig,
       "commonRoleMaxRoles": commonRoleMaxRoles,
       "commonRoleTable": commonRoleTable,
       "commonRoleEntry": commonRoleEntry,
       "commonRoleName": commonRoleName,
       "commonRoleDescription": commonRoleDescription,
       "commonRoleScopeRestriction": commonRoleScopeRestriction,
       "commonRoleScope1": commonRoleScope1,
       "commonRoleScope2": commonRoleScope2,
       "commonRoleRowStatus": commonRoleRowStatus,
       "ccrRuleConfig": ccrRuleConfig,
       "commonRoleMaxRulesPerRole": commonRoleMaxRulesPerRole,
       "commonRoleRuleTable": commonRoleRuleTable,
       "commonRoleRuleEntry": commonRoleRuleEntry,
       "commonRoleRuleIndex": commonRoleRuleIndex,
       "commonRoleRuleFeatureName": commonRoleRuleFeatureName,
       "commonRoleRuleOperation": commonRoleRuleOperation,
       "commonRoleRuleOperPermitted": commonRoleRuleOperPermitted,
       "commonRoleRuleRowStatus": commonRoleRuleRowStatus,
       "ciscoCommonRolesMIBConformance": ciscoCommonRolesMIBConformance,
       "ciscoCommonRolesMIBCompliances": ciscoCommonRolesMIBCompliances,
       "ciscoCommonRolesMIBCompliance": ciscoCommonRolesMIBCompliance,
       "ciscoCommonRolesExtMIBCompliance": ciscoCommonRolesExtMIBCompliance,
       "ciscoCommonRolesMIBGroups": ciscoCommonRolesMIBGroups,
       "ccrmConfigurationGroup": ccrmConfigurationGroup,
       "ccrmConfigurationExtGroup": ccrmConfigurationExtGroup}
)
