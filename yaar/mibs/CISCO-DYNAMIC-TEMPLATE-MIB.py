# SNMP MIB module (CISCO-DYNAMIC-TEMPLATE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DYNAMIC-TEMPLATE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:15 2026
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

(CbpElementName,) = mibBuilder.importSymbols(
    "CISCO-CBP-TC-MIB",
    "CbpElementName")

(DynamicTemplateName,
 DynamicTemplateTargetId,
 DynamicTemplateTargetType,
 DynamicTemplateType) = mibBuilder.importSymbols(
    "CISCO-DYNAMIC-TEMPLATE-TC-MIB",
    "DynamicTemplateName",
    "DynamicTemplateTargetId",
    "DynamicTemplateTargetType",
    "DynamicTemplateType")

(UnicastRpfOptions,
 UnicastRpfType) = mibBuilder.importSymbols(
    "CISCO-IP-URPF-MIB",
    "UnicastRpfOptions",
    "UnicastRpfType")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoVrfName,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoVrfName")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(InetAddressIPv4,
 InetAddressIPv6,
 InetAddressPrefixLength) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressIPv4",
    "InetAddressIPv6",
    "InetAddressPrefixLength")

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
 MacAddress,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoDynamicTemplateMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784)
)
if mibBuilder.loadTexts:
    ciscoDynamicTemplateMIB.setRevisions(
        ("2007-09-06 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDynamicTemplateMIB.setLastUpdated("200709060000Z")
if mibBuilder.loadTexts:
    ciscoDynamicTemplateMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDynamicTemplateMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoDynamicTemplateMIB.setDescription("This MIB defines objects that describe dynamic templates. A dynamic template is a set of configuration attributes that a system can dynamically apply to a target. The target of a dynamic template is the entity configured by the system using the configuration attributes contained by a template. At the time of this writing, an interface represents the only valid target of a dynamic template. However, the architecture does not prevent other target types, and hence, the MIB definition generalizes the notion of a target to allow for this. Generally, the system does not directly apply the attributes contained by a dynamic template to an associated target. The system might generate a derived configuration from the set of dynamic templates associated with the target. A derived configuration represents the union of the configuration attributes contained by each associated dynamic template. In the case of a conflict (i.e., more than one dynamic template specifies the same configuration attribute), the system accepts the configuration attribute from the dynamic template with the highest precedence.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDynamicTemplateMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDynamicTemplateMIBNotifs = _CiscoDynamicTemplateMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 0)
)
_CiscoDynamicTemplateMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDynamicTemplateMIBObjects = _CiscoDynamicTemplateMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1)
)
_CdtBase_ObjectIdentity = ObjectIdentity
cdtBase = _CdtBase_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1)
)
_CdtTemplateTable_Object = MibTable
cdtTemplateTable = _CdtTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cdtTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateTable.setDescription("This table lists the dynamic templates maintained by the system, including those that have been locally-configured on the system and those pushed to the system by external policy servers.")
_CdtTemplateEntry_Object = MibTableRow
cdtTemplateEntry = _CdtTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 1, 1)
)
cdtTemplateEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateName"),
)
if mibBuilder.loadTexts:
    cdtTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateEntry.setDescription("An entry describes a dynamic template, which serves as a container for configuration attributes. The configuration attributes contained by a dynamic template depends on its type. The system automatically creates a corresponding entry when a dynamic template has been created through another management entity (e.g., the system's local console). Likewise, the system automatically destroys a corresponding entry when a dynamic template has been destroyed through another management entity. The system automatically creates a corresponding entry when an external policy server pushes a user profile or a service profile to the system. The system automatically creates a corresponding entry when it generates a derived configuration.")
_CdtTemplateName_Type = DynamicTemplateName
_CdtTemplateName_Object = MibTableColumn
cdtTemplateName = _CdtTemplateName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 1, 1, 1),
    _CdtTemplateName_Type()
)
cdtTemplateName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdtTemplateName.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateName.setDescription("This object indicates a string-value that uniquely identifies the dynamic template. If the corresponding instance of cdtTemplateSrc is not 'local', then the system automatically generates the name identifying the dynamic template.")
_CdtTemplateStatus_Type = RowStatus
_CdtTemplateStatus_Object = MibTableColumn
cdtTemplateStatus = _CdtTemplateStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 1, 1, 2),
    _CdtTemplateStatus_Type()
)
cdtTemplateStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtTemplateStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateStatus.setDescription("This object specifies the status of the dynamic template. The following columns must be valid before activating a dynamic template: - cdtTemplateStorage - cdtTemplateType However, these objects specify a default value. Thus, it is possible to use create-and-go semantics without setting any additional columns. An implementation must allow the EMS/NMS to modify any column when this column is 'active', including columns defined in tables that have a one-to-one or sparse dependent relationship on this table.")


class _CdtTemplateStorage_Type(StorageType):
    """Custom type cdtTemplateStorage based on StorageType"""
    defaultValue = 2


_CdtTemplateStorage_Type.__name__ = "StorageType"
_CdtTemplateStorage_Object = MibTableColumn
cdtTemplateStorage = _CdtTemplateStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 1, 1, 3),
    _CdtTemplateStorage_Type()
)
cdtTemplateStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtTemplateStorage.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateStorage.setDescription("This object specifies what happens to the dynamic template upon restart. If the corresponding instance of cdtTemplateSrc is not 'local', then this column must be 'volatile'.")


class _CdtTemplateType_Type(DynamicTemplateType):
    """Custom type cdtTemplateType based on DynamicTemplateType"""
    defaultValue = 1


_CdtTemplateType_Type.__name__ = "DynamicTemplateType"
_CdtTemplateType_Object = MibTableColumn
cdtTemplateType = _CdtTemplateType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 1, 1, 4),
    _CdtTemplateType_Type()
)
cdtTemplateType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtTemplateType.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateType.setDescription("This object indicates the types of dynamic template.")


class _CdtTemplateSrc_Type(Integer32):
    """Custom type cdtTemplateSrc based on Integer32"""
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
        *(("other", 1),
          ("derived", 2),
          ("local", 3),
          ("aaaUserProfile", 4),
          ("aaaServiceProfile", 5))
    )


_CdtTemplateSrc_Type.__name__ = "Integer32"
_CdtTemplateSrc_Object = MibTableColumn
cdtTemplateSrc = _CdtTemplateSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 1, 1, 5),
    _CdtTemplateSrc_Type()
)
cdtTemplateSrc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdtTemplateSrc.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateSrc.setDescription("This object specifies the source of the dynamic template: 'other' The implementation of the MIB module does not recognize the source of the dynamic template. 'derived' The system created the set of attributes from one or more dynamic templates. 'local' The dynamic template was locally configured through a management entity, such as the local console or a SNMP entity. 'aaaUserProfile' The dynamic template originated from a user profile pushed from an external policy server. 'aaaServiceProfile' The dynamic template originated from a service profile pushed from an external policy server.")


class _CdtTemplateUsageCount_Type(Unsigned32):
    """Custom type cdtTemplateUsageCount based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdtTemplateUsageCount_Type.__name__ = "Unsigned32"
_CdtTemplateUsageCount_Object = MibTableColumn
cdtTemplateUsageCount = _CdtTemplateUsageCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 1, 1, 6),
    _CdtTemplateUsageCount_Type()
)
cdtTemplateUsageCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdtTemplateUsageCount.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateUsageCount.setDescription("This object specifies the number of targets using a dynamic template")
_CdtTemplateTargetTable_Object = MibTable
cdtTemplateTargetTable = _CdtTemplateTargetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cdtTemplateTargetTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateTargetTable.setDescription("This table contains a list of targets associated with one or more dynamic templates.")
_CdtTemplateTargetEntry_Object = MibTableRow
cdtTemplateTargetEntry = _CdtTemplateTargetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 2, 1)
)
cdtTemplateTargetEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateTargetType"),
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateTargetId"),
)
if mibBuilder.loadTexts:
    cdtTemplateTargetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateTargetEntry.setDescription("An entry describes a target associated with one or more dynamic templates. The system automatically creates an entry when it associates a dynamic template to a target. Likewise, the system automatically destroys an entry when a target no longer has any associated dynamic templates.")
_CdtTemplateTargetType_Type = DynamicTemplateTargetType
_CdtTemplateTargetType_Object = MibTableColumn
cdtTemplateTargetType = _CdtTemplateTargetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 2, 1, 1),
    _CdtTemplateTargetType_Type()
)
cdtTemplateTargetType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdtTemplateTargetType.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateTargetType.setDescription("This object indicates the type of target.")
_CdtTemplateTargetId_Type = DynamicTemplateTargetId
_CdtTemplateTargetId_Object = MibTableColumn
cdtTemplateTargetId = _CdtTemplateTargetId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 2, 1, 2),
    _CdtTemplateTargetId_Type()
)
cdtTemplateTargetId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdtTemplateTargetId.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateTargetId.setDescription("This object uniquely identifies the target within the scope of its type.")
_CdtTemplateTargetStatus_Type = RowStatus
_CdtTemplateTargetStatus_Object = MibTableColumn
cdtTemplateTargetStatus = _CdtTemplateTargetStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 2, 1, 3),
    _CdtTemplateTargetStatus_Type()
)
cdtTemplateTargetStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtTemplateTargetStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateTargetStatus.setDescription("This object specifies the status of the dynamic template target. The following columns must be valid before activating a subscriber access profile: - cdtTemplateTargetStorage However, these objects specify a default value. Thus, it is possible to use create-and-go semantics without setting any additional columns. An implementation must allow the EMS/NMS to modify any column when this column is 'active', including columns defined in tables that have a one-to-one or sparse dependent relationship on this table.")


class _CdtTemplateTargetStorage_Type(StorageType):
    """Custom type cdtTemplateTargetStorage based on StorageType"""
    defaultValue = 2


_CdtTemplateTargetStorage_Type.__name__ = "StorageType"
_CdtTemplateTargetStorage_Object = MibTableColumn
cdtTemplateTargetStorage = _CdtTemplateTargetStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 2, 1, 4),
    _CdtTemplateTargetStorage_Type()
)
cdtTemplateTargetStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtTemplateTargetStorage.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateTargetStorage.setDescription("This object specifies what happens to the dynamic template target upon restart.")
_CdtTemplateAssociationTable_Object = MibTable
cdtTemplateAssociationTable = _CdtTemplateAssociationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cdtTemplateAssociationTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateAssociationTable.setDescription("This table contains a list of templates associated with each target. This table has an expansion dependent relationship on the cdtTemplateTargetTable, containing zero or more rows for each target.")
_CdtTemplateAssociationEntry_Object = MibTableRow
cdtTemplateAssociationEntry = _CdtTemplateAssociationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 3, 1)
)
cdtTemplateAssociationEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateTargetType"),
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateTargetId"),
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateAssociationName"),
)
if mibBuilder.loadTexts:
    cdtTemplateAssociationEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateAssociationEntry.setDescription("An entry indicates an association of a dynamic template with a target. The system automatically creates an entry when it associates a dynamic template to a target. The system also creates an entry when it derives the configuration that it applies to a target. The system automatically destroys an entry under the following circumstances: 1) The target indicated by the entry no longer exists. 2) The association between the target and the dynamic template no longer exists.")
_CdtTemplateAssociationName_Type = DynamicTemplateName
_CdtTemplateAssociationName_Object = MibTableColumn
cdtTemplateAssociationName = _CdtTemplateAssociationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 3, 1, 1),
    _CdtTemplateAssociationName_Type()
)
cdtTemplateAssociationName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdtTemplateAssociationName.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateAssociationName.setDescription("This object indicates the name of the template associated with the target.")


class _CdtTemplateAssociationPrecedence_Type(Unsigned32):
    """Custom type cdtTemplateAssociationPrecedence based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdtTemplateAssociationPrecedence_Type.__name__ = "Unsigned32"
_CdtTemplateAssociationPrecedence_Object = MibTableColumn
cdtTemplateAssociationPrecedence = _CdtTemplateAssociationPrecedence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 3, 1, 2),
    _CdtTemplateAssociationPrecedence_Type()
)
cdtTemplateAssociationPrecedence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdtTemplateAssociationPrecedence.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateAssociationPrecedence.setDescription("This object indicates the relative precedence of the associated dynamic template. Lower values have higher precedence than higher values.")
_CdtTemplateUsageTable_Object = MibTable
cdtTemplateUsageTable = _CdtTemplateUsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cdtTemplateUsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateUsageTable.setDescription("This table contains a list of targets using each dynamic template. This table has an expansion dependent relationship on the cdtTemplateTable, containing zero or more rows for each dynamic template.")
_CdtTemplateUsageEntry_Object = MibTableRow
cdtTemplateUsageEntry = _CdtTemplateUsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 4, 1)
)
cdtTemplateUsageEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateName"),
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateUsageTargetType"),
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateUsageTargetId"),
)
if mibBuilder.loadTexts:
    cdtTemplateUsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateUsageEntry.setDescription("An entry indicates a target using the dynamic template. The system automatically creates an entry when it associates a dynamic template to a target. The system also creates an entry when it derives the configuration that it applies to a target. The system automatically destroys an entry under the following circumstances: 1) The target indicated by the entry no longer exists. 2) The association between the target and the dynamic template no longer exists.")
_CdtTemplateUsageTargetType_Type = DynamicTemplateTargetType
_CdtTemplateUsageTargetType_Object = MibTableColumn
cdtTemplateUsageTargetType = _CdtTemplateUsageTargetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 4, 1, 1),
    _CdtTemplateUsageTargetType_Type()
)
cdtTemplateUsageTargetType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdtTemplateUsageTargetType.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateUsageTargetType.setDescription("This object indicates the type of target using the dynamic template.")
_CdtTemplateUsageTargetId_Type = DynamicTemplateTargetId
_CdtTemplateUsageTargetId_Object = MibTableColumn
cdtTemplateUsageTargetId = _CdtTemplateUsageTargetId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 4, 1, 2),
    _CdtTemplateUsageTargetId_Type()
)
cdtTemplateUsageTargetId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdtTemplateUsageTargetId.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateUsageTargetId.setDescription("This object indicates the name of the target using the dynamic template")
_CdtTemplateCommonTable_Object = MibTable
cdtTemplateCommonTable = _CdtTemplateCommonTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cdtTemplateCommonTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateCommonTable.setDescription("This table contains attributes relating to all dynamic templates. Observe that the type of dynamic templates containing these attributes may change with the addition of new dynamic template types. This table has a sparse-dependent relationship on the cdtTemplateTable, containing a row for each dynamic template having a cdtTemplateType of one of the following values: 'derived' 'ppp' 'ethernet' 'ipSubscriber' 'service'")
_CdtTemplateCommonEntry_Object = MibTableRow
cdtTemplateCommonEntry = _CdtTemplateCommonEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1)
)
cdtTemplateCommonEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateName"),
)
if mibBuilder.loadTexts:
    cdtTemplateCommonEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtTemplateCommonEntry.setDescription("An entry containing attributes relating to any target. The system automatically creates an entry when the system or the EMS/NMS creates a row in the cdtTemplateTable with a cdtTemplateType of on the following values: 'derived' 'ppp' 'ethernet' 'ipSubscriber' 'service' Likewise, the system automatically destroys an entry when the system or the EMS/NMS destroys the corresponding row in the cdtTemplateTable.")


class _CdtCommonValid_Type(Bits):
    """Custom type cdtCommonValid based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("descr", 0),
          ("keepalive", 1),
          ("vrf", 2),
          ("addrPool", 3),
          ("ipv4AccessGroup", 4),
          ("ipv4Unreachables", 5),
          ("ipv6AccessGroup", 6),
          ("ipv6Unreachables", 7),
          ("srvSubControl", 8),
          ("srvRedirect", 9),
          ("srvAcct", 10),
          ("srvQos", 11),
          ("srvNetflow", 12))
    )

_CdtCommonValid_Type.__name__ = "Bits"
_CdtCommonValid_Object = MibTableColumn
cdtCommonValid = _CdtCommonValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 1),
    _CdtCommonValid_Type()
)
cdtCommonValid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonValid.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonValid.setDescription("This object specifies which attributes in the dynamic template have been configured to valid values. Each bit in this bit string corresponds to a column in this table. If the bit is '0', then the value of the corresponding column is not valid. If the bit is '1', then the value of the corresponding column has been configured to a valid value. The following list specifies the mappings between bits and the columns: 'descr' => cdtCommonDescr 'keepaliveInt' => cdtCommonKeepaliveInt 'keepaliveRetries' => cdtCommonKeepaliveRetries 'vrf' => cdtCommonVrf 'addrPool' => cdtCommonAddrPool 'ipv4AccessGroup' => cdtCommonIpv4AccessGroup 'ipv4Unreachables' => cdtCommonIpv4Unreachables 'ipv6AccessGroup' => cdtCommonIpv6AccessGroup 'ipv6Unreachables' => cdtCommonIpv6Unreachables 'srvSubControl' => cdtCommonSrvSubControl 'srvRedirect' => cdtCommonSrvRedirect 'srvAcct' => cdtCommonSrvAcct 'srvQos' => cdtCommonSrvQos 'srvNetflow' => cdtCommonSrvNetflow")


class _CdtCommonDescr_Type(SnmpAdminString):
    """Custom type cdtCommonDescr based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtCommonDescr_Type.__name__ = "SnmpAdminString"
_CdtCommonDescr_Object = MibTableColumn
cdtCommonDescr = _CdtCommonDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 2),
    _CdtCommonDescr_Type()
)
cdtCommonDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonDescr.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonDescr.setDescription("This object specifies a human-readable description for the dynamic template. This column is valid only if the 'descr' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonKeepaliveInt_Type(Unsigned32):
    """Custom type cdtCommonKeepaliveInt based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdtCommonKeepaliveInt_Type.__name__ = "Unsigned32"
_CdtCommonKeepaliveInt_Object = MibTableColumn
cdtCommonKeepaliveInt = _CdtCommonKeepaliveInt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 3),
    _CdtCommonKeepaliveInt_Type()
)
cdtCommonKeepaliveInt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonKeepaliveInt.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonKeepaliveInt.setUnits("seconds")
if mibBuilder.loadTexts:
    cdtCommonKeepaliveInt.setDescription("This object specifies the interval that the system sends keepalive messages to a target. This column is valid only if the 'keepaliveInterval' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonKeepaliveRetries_Type(Unsigned32):
    """Custom type cdtCommonKeepaliveRetries based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CdtCommonKeepaliveRetries_Type.__name__ = "Unsigned32"
_CdtCommonKeepaliveRetries_Object = MibTableColumn
cdtCommonKeepaliveRetries = _CdtCommonKeepaliveRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 4),
    _CdtCommonKeepaliveRetries_Type()
)
cdtCommonKeepaliveRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonKeepaliveRetries.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonKeepaliveRetries.setUnits("retries")
if mibBuilder.loadTexts:
    cdtCommonKeepaliveRetries.setDescription("This object specifies the number of times the system will resend a keepalive message without a response before it transitions a target to an operationally down state. This column is valid only if the 'keepaliveRetries' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonVrf_Type(CiscoVrfName):
    """Custom type cdtCommonVrf based on CiscoVrfName"""
    defaultValue = OctetString("")


_CdtCommonVrf_Type.__name__ = "CiscoVrfName"
_CdtCommonVrf_Object = MibTableColumn
cdtCommonVrf = _CdtCommonVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 5),
    _CdtCommonVrf_Type()
)
cdtCommonVrf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonVrf.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonVrf.setDescription("This object specifies the name of the VRF with which a target has an association. This column is valid only if the 'vrf' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonAddrPool_Type(SnmpAdminString):
    """Custom type cdtCommonAddrPool based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtCommonAddrPool_Type.__name__ = "SnmpAdminString"
_CdtCommonAddrPool_Object = MibTableColumn
cdtCommonAddrPool = _CdtCommonAddrPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 6),
    _CdtCommonAddrPool_Type()
)
cdtCommonAddrPool.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonAddrPool.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonAddrPool.setDescription("This object specifies the name of the IP address pool the system will use to assign an IP address to a peer of a target. This column is valid only if the 'addrPool' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonIpv4AccessGroup_Type(SnmpAdminString):
    """Custom type cdtCommonIpv4AccessGroup based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtCommonIpv4AccessGroup_Type.__name__ = "SnmpAdminString"
_CdtCommonIpv4AccessGroup_Object = MibTableColumn
cdtCommonIpv4AccessGroup = _CdtCommonIpv4AccessGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 7),
    _CdtCommonIpv4AccessGroup_Type()
)
cdtCommonIpv4AccessGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonIpv4AccessGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonIpv4AccessGroup.setDescription("This object specifies the name (or number) of the IPv4 ACL applied to a target. This column is valid only if the 'ipv4AccessGroup' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonIpv4Unreachables_Type(TruthValue):
    """Custom type cdtCommonIpv4Unreachables based on TruthValue"""
    defaultValue = 1


_CdtCommonIpv4Unreachables_Type.__name__ = "TruthValue"
_CdtCommonIpv4Unreachables_Object = MibTableColumn
cdtCommonIpv4Unreachables = _CdtCommonIpv4Unreachables_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 8),
    _CdtCommonIpv4Unreachables_Type()
)
cdtCommonIpv4Unreachables.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonIpv4Unreachables.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonIpv4Unreachables.setDescription("This object specifies whether a target generates ICMPv4 unreachable messages. This column is valid only if the 'ipv4Unreachables' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonIpv6AccessGroup_Type(SnmpAdminString):
    """Custom type cdtCommonIpv6AccessGroup based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtCommonIpv6AccessGroup_Type.__name__ = "SnmpAdminString"
_CdtCommonIpv6AccessGroup_Object = MibTableColumn
cdtCommonIpv6AccessGroup = _CdtCommonIpv6AccessGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 9),
    _CdtCommonIpv6AccessGroup_Type()
)
cdtCommonIpv6AccessGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonIpv6AccessGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonIpv6AccessGroup.setDescription("This object specifies the name (or number) of the IPv4 ACL applied to a target. This column is valid only if the 'ipv6AccessGroup' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonIpv6Unreachables_Type(TruthValue):
    """Custom type cdtCommonIpv6Unreachables based on TruthValue"""
    defaultValue = 1


_CdtCommonIpv6Unreachables_Type.__name__ = "TruthValue"
_CdtCommonIpv6Unreachables_Object = MibTableColumn
cdtCommonIpv6Unreachables = _CdtCommonIpv6Unreachables_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 10),
    _CdtCommonIpv6Unreachables_Type()
)
cdtCommonIpv6Unreachables.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonIpv6Unreachables.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonIpv6Unreachables.setDescription("This object specifies whether a target generates ICMPv6 unreachable messages. This column is valid only if the 'ipv6Unreachables' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonSrvSubControl_Type(CbpElementName):
    """Custom type cdtCommonSrvSubControl based on CbpElementName"""
    defaultValue = OctetString("")


_CdtCommonSrvSubControl_Type.__name__ = "CbpElementName"
_CdtCommonSrvSubControl_Object = MibTableColumn
cdtCommonSrvSubControl = _CdtCommonSrvSubControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 11),
    _CdtCommonSrvSubControl_Type()
)
cdtCommonSrvSubControl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonSrvSubControl.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonSrvSubControl.setDescription("This object specifies the name of the subscriber control policy applied to a target. The system should assume that the cbpPolicyMapType (defined by the CISCO-CBP-BASE-CFG-MIB) of the policy is cbpPmtControlSubscriber (defined by the CISCO-CBP-TYPE-OID-MIB). This column is valid only if the 'srvSubControl' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonSrvRedirect_Type(CbpElementName):
    """Custom type cdtCommonSrvRedirect based on CbpElementName"""
    defaultValue = OctetString("")


_CdtCommonSrvRedirect_Type.__name__ = "CbpElementName"
_CdtCommonSrvRedirect_Object = MibTableColumn
cdtCommonSrvRedirect = _CdtCommonSrvRedirect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 12),
    _CdtCommonSrvRedirect_Type()
)
cdtCommonSrvRedirect.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonSrvRedirect.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonSrvRedirect.setDescription("This object specifies the name of the traffic redirect policy applied to a target. The system should assume that the cbpPolicyMapType (defined by the CISCO-CBP-BASE-CFG-MIB) of the policy is cbpPmtTrafficRedirect (defined by the CISCO-CBP-TYPE-OID-MIB). This column is valid only if the 'srvRedirect' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonSrvAcct_Type(CbpElementName):
    """Custom type cdtCommonSrvAcct based on CbpElementName"""
    defaultValue = OctetString("")


_CdtCommonSrvAcct_Type.__name__ = "CbpElementName"
_CdtCommonSrvAcct_Object = MibTableColumn
cdtCommonSrvAcct = _CdtCommonSrvAcct_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 13),
    _CdtCommonSrvAcct_Type()
)
cdtCommonSrvAcct.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonSrvAcct.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonSrvAcct.setDescription("This object specifies the name of the traffic accounting policy applied to a target. The system should assume that the cbpPolicyMapType (defined by the CISCO-CBP-BASE-CFG-MIB) of the policy is cbpPmtTrafficAccounting (defined by the CISCO-CBP-TYPE-OID-MIB). This column is valid only if the 'srvAcct' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonSrvQos_Type(CbpElementName):
    """Custom type cdtCommonSrvQos based on CbpElementName"""
    defaultValue = OctetString("")


_CdtCommonSrvQos_Type.__name__ = "CbpElementName"
_CdtCommonSrvQos_Object = MibTableColumn
cdtCommonSrvQos = _CdtCommonSrvQos_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 14),
    _CdtCommonSrvQos_Type()
)
cdtCommonSrvQos.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonSrvQos.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonSrvQos.setDescription("This object specifies the name of the traffic QoS policy applied to a target. The system should assume that the cbpPolicyMapType (defined by the CISCO-CBP-BASE-CFG-MIB) of the policy is cbpPmtQos (defined by the CISCO-CBP-TYPE-OID-MIB). This column is valid only if the 'srvQos' bit of the corresponding instance of cdtCommonValid is '1'.")


class _CdtCommonSrvNetflow_Type(CbpElementName):
    """Custom type cdtCommonSrvNetflow based on CbpElementName"""
    defaultValue = OctetString("")


_CdtCommonSrvNetflow_Type.__name__ = "CbpElementName"
_CdtCommonSrvNetflow_Object = MibTableColumn
cdtCommonSrvNetflow = _CdtCommonSrvNetflow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 1, 5, 1, 15),
    _CdtCommonSrvNetflow_Type()
)
cdtCommonSrvNetflow.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtCommonSrvNetflow.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonSrvNetflow.setDescription("This object specifies the name of the NetFlow policy applied to a target. The system should assume that the cbpPolicyMapType (defined by the CISCO-CBP-BASE-CFG-MIB) of the policy is cbpPmtNetflow (defined by the CISCO-CBP-TYPE-OID-MIB). This column is valid only if the 'srvNetflow' bit of the corresponding instance of cdtCommonValid is '1'.")
_CdtCommonIf_ObjectIdentity = ObjectIdentity
cdtCommonIf = _CdtCommonIf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2)
)
_CdtIfTemplateTable_Object = MibTable
cdtIfTemplateTable = _CdtIfTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cdtIfTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfTemplateTable.setDescription("This table contains attributes relating to interface configuration. This table has a sparse-dependent relationship on the cdtTemplateTable, containing a row for each dynamic template having a cdtTemplateType of one of the following values: 'derived' 'ppp' 'ethernet' 'ipSubscriber'")
_CdtIfTemplateEntry_Object = MibTableRow
cdtIfTemplateEntry = _CdtIfTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1)
)
cdtIfTemplateEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateName"),
)
if mibBuilder.loadTexts:
    cdtIfTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfTemplateEntry.setDescription("An entry containing attributes relating to interface configuration. The system automatically creates an entry when the system or the EMS/NMS creates a row in the cdtTemplateTable with a cdtTemplateType of one of the following values: 'derived' 'ppp' 'ethernet' 'ipSubscriber' Likewise, the system automatically destroys an entry when the system or the EMS/NMS destroys the corresponding row in the cdtTemplateTable.")


class _CdtIfValid_Type(Bits):
    """Custom type cdtIfValid based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("mtu", 0),
          ("cdpEnable", 1),
          ("flowMonitor", 2),
          ("ipv4Unnumbered", 3),
          ("ipv4SubEnable", 4),
          ("ipv4Mtu", 5),
          ("ipv4TcpMssAdjust", 6),
          ("ipv4VerifyUniRpf", 7),
          ("ipv4VerifyUniRpfAcl", 8),
          ("ipv4VerifyUniRpfOpts", 9),
          ("ipv6Enable", 10),
          ("ipv6SubEnable", 11),
          ("ipv6TcpMssAdjust", 12),
          ("ipv6VerifyUniRpf", 13),
          ("ipv6VerifyUniRpfAcl", 14),
          ("ipv6VerifyUniRpfOpts", 15),
          ("ipv6NdPrefix", 16),
          ("ipv6NdValidLife", 17),
          ("ipv6NdPreferredLife", 18),
          ("ipv6NdOpts", 19),
          ("ipv6NdDadAttempts", 20),
          ("ipv6NdNsInterval", 21),
          ("ipv6NdReachableTime", 22),
          ("ipv6NdRaIntervalMax", 23),
          ("ipv6NdRaIntervalMin", 24),
          ("ipv6NdRaLife", 25),
          ("ipv6NdRaRouterPreference", 26))
    )

_CdtIfValid_Type.__name__ = "Bits"
_CdtIfValid_Object = MibTableColumn
cdtIfValid = _CdtIfValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 1),
    _CdtIfValid_Type()
)
cdtIfValid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfValid.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfValid.setDescription("This object specifies which attributes in the dynamic template have been configured to valid values. Each bit in this bit string corresponds to a column in this table. If the bit is '0', then the value of the corresponding column is not valid. If the bit is '1', then the value of the corresponding column has been configured to a valid value. The following list specifies the mappings between bits and the columns: 'mtu' => cdtIfMtu 'cdpEnable' => cdtIfCdpEnable 'flowMonitor' => cdtIfFlowMonitor 'ipv4Unnumbered' => cdtIfIpv4Unnumbered 'ipv4SubEnable' => cdtIfIpv4SubEnable 'ipv4Mtu' => cdtIfIpv4Mtu 'ipv4TcpMssAdjust' => cdtIfIpv4TcpMssAdjust 'ipv4VerifyUniRpf' => cdtIfIpv4VerifyUniRpf 'ipv4VerifyUniRpfAcl' => cdtIfIpv4VerifyUniRpfAcl 'ipv4VerifyUniRpfOpts' => cdtIfIpv4VerifyUniRpfOpts 'ipv6Enable' => cdtIfIpv6Enable 'ipv6SubEnable' => cdtIfIpv6SubEnable 'ipv6TcpMssAdjust' => cdtIfIpv6TcpMssAdjust 'ipv6VerifyUniRpf' => cdtIfIpv6VerifyUniRpf 'ipv6VerifyUniRpfAcl' => cdtIfIpv6VerifyUniRpfAcl 'ipv6VerifyUniRpfOpts' => cdtIfIpv6VerifyUniRpfOpts 'ipv6NdPrefix' => cdtIfIpv6NdPrefix, cdtIfIpv6NdPrefixLength 'ipv6NdValidLife' => cdtIfIpv6NdValidLife 'ipv6NdPreferredLife' => cdtIfIpv6NdPreferredLife 'ipv6NdOpts' => cdtIfIpv6NdOpts 'ipv6NdDadAttempts' => cdtIfIpv6NdDadAttempts 'ipv6NdNsInterval' => cdtIfIpv6NdNsInterval 'ipv6NdReacableTime' => cdtIfIpv6NdReacableTime 'ipv6NdRaIntervalMax' => cdtIfIpv6NdRaIntervalUnits, cdtIfIpv6NdRaIntervalMax 'ipv6NdRaIntervalMin' => cdtIfIpv6NdRaIntervalMin 'ipv6NdRaLife' => cdtIfIpv6NdRaLife 'ipv6NdRouterPreference'' => cdtIfIpv6NdRouterPreference")


class _CdtIfMtu_Type(Unsigned32):
    """Custom type cdtIfMtu based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(64, 65535),
    )


_CdtIfMtu_Type.__name__ = "Unsigned32"
_CdtIfMtu_Object = MibTableColumn
cdtIfMtu = _CdtIfMtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 2),
    _CdtIfMtu_Type()
)
cdtIfMtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfMtu.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfMtu.setUnits("octets")
if mibBuilder.loadTexts:
    cdtIfMtu.setDescription("This object specifies the Maximum Transfer Unit (MTU) size for all packets sent on the target interface. The value '0' cannot be written to an instance of this object. However, it serves as a convenient value when the column is not valid. This column is valid only if the 'mtu' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfCdpEnable_Type(TruthValue):
    """Custom type cdtIfCdpEnable based on TruthValue"""
    defaultValue = 2


_CdtIfCdpEnable_Type.__name__ = "TruthValue"
_CdtIfCdpEnable_Object = MibTableColumn
cdtIfCdpEnable = _CdtIfCdpEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 3),
    _CdtIfCdpEnable_Type()
)
cdtIfCdpEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfCdpEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfCdpEnable.setDescription("This object specifies whether the target interface participates in the Cisco Discovery Protocol (CDP). This column is valid only if the 'cdpEnable' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfFlowMonitor_Type(SnmpAdminString):
    """Custom type cdtIfFlowMonitor based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtIfFlowMonitor_Type.__name__ = "SnmpAdminString"
_CdtIfFlowMonitor_Object = MibTableColumn
cdtIfFlowMonitor = _CdtIfFlowMonitor_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 4),
    _CdtIfFlowMonitor_Type()
)
cdtIfFlowMonitor.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfFlowMonitor.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfFlowMonitor.setDescription("This object specifies the name of the flow monitor associated with the target interface. This column is valid only if the 'flowMonitor' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv4Unnumbered_Type(InterfaceIndexOrZero):
    """Custom type cdtIfIpv4Unnumbered based on InterfaceIndexOrZero"""
    defaultValue = 0


_CdtIfIpv4Unnumbered_Type.__name__ = "InterfaceIndexOrZero"
_CdtIfIpv4Unnumbered_Object = MibTableColumn
cdtIfIpv4Unnumbered = _CdtIfIpv4Unnumbered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 5),
    _CdtIfIpv4Unnumbered_Type()
)
cdtIfIpv4Unnumbered.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv4Unnumbered.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv4Unnumbered.setDescription("This object specifies the interface of the source address that the target interface uses when originating IPv4 packets. The value '0' cannot be written to an instance of this object. However, it serves as a convenient value when the column is not valid (e.g., immediately following the creation of an instance of the object). This column is valid only if the 'ipv4Unnumbered' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv4SubEnable_Type(TruthValue):
    """Custom type cdtIfIpv4SubEnable based on TruthValue"""
    defaultValue = 2


_CdtIfIpv4SubEnable_Type.__name__ = "TruthValue"
_CdtIfIpv4SubEnable_Object = MibTableColumn
cdtIfIpv4SubEnable = _CdtIfIpv4SubEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 6),
    _CdtIfIpv4SubEnable_Type()
)
cdtIfIpv4SubEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv4SubEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv4SubEnable.setDescription("This object specifies whether the target interface allows IPv4 subscriber sessions. This column is valid only if the 'ipv4SubEnable' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv4Mtu_Type(Unsigned32):
    """Custom type cdtIfIpv4Mtu based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(128, 65535),
    )


_CdtIfIpv4Mtu_Type.__name__ = "Unsigned32"
_CdtIfIpv4Mtu_Object = MibTableColumn
cdtIfIpv4Mtu = _CdtIfIpv4Mtu_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 7),
    _CdtIfIpv4Mtu_Type()
)
cdtIfIpv4Mtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv4Mtu.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv4Mtu.setUnits("octets")
if mibBuilder.loadTexts:
    cdtIfIpv4Mtu.setDescription("This object specifies the Maximum Transfer Unit (MTU) size for IPv4 packets sent on the target interface. The value '0' cannot be written to an instance of this object. However, it serves as a convenient value when the column is not valid. This column is valid only if the 'ipv4Mtu' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv4TcpMssAdjust_Type(Unsigned32):
    """Custom type cdtIfIpv4TcpMssAdjust based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(500, 1460),
    )


_CdtIfIpv4TcpMssAdjust_Type.__name__ = "Unsigned32"
_CdtIfIpv4TcpMssAdjust_Object = MibTableColumn
cdtIfIpv4TcpMssAdjust = _CdtIfIpv4TcpMssAdjust_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 8),
    _CdtIfIpv4TcpMssAdjust_Type()
)
cdtIfIpv4TcpMssAdjust.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv4TcpMssAdjust.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv4TcpMssAdjust.setUnits("octets")
if mibBuilder.loadTexts:
    cdtIfIpv4TcpMssAdjust.setDescription("This object specifies the adjustment to the Maximum Segment Size (MSS) of TCP SYN packets received by the target interface contained in IPv4 datagrams. The value '0' cannot be written to an instance of this object. However, it serves as a convenient value when the column is not valid. This column is valid only if the 'ipv4TcpMssAdjust' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv4VerifyUniRpf_Type(UnicastRpfType):
    """Custom type cdtIfIpv4VerifyUniRpf based on UnicastRpfType"""
    defaultValue = 3


_CdtIfIpv4VerifyUniRpf_Type.__name__ = "UnicastRpfType"
_CdtIfIpv4VerifyUniRpf_Object = MibTableColumn
cdtIfIpv4VerifyUniRpf = _CdtIfIpv4VerifyUniRpf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 9),
    _CdtIfIpv4VerifyUniRpf_Type()
)
cdtIfIpv4VerifyUniRpf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv4VerifyUniRpf.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv4VerifyUniRpf.setDescription("This object specifies whether the type of unicast RPF the system performs on IPv4 packets received by the target interface. This column is valid only if the 'ipv4VerifyUniRpf' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv4VerifyUniRpfAcl_Type(SnmpAdminString):
    """Custom type cdtIfIpv4VerifyUniRpfAcl based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtIfIpv4VerifyUniRpfAcl_Type.__name__ = "SnmpAdminString"
_CdtIfIpv4VerifyUniRpfAcl_Object = MibTableColumn
cdtIfIpv4VerifyUniRpfAcl = _CdtIfIpv4VerifyUniRpfAcl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 10),
    _CdtIfIpv4VerifyUniRpfAcl_Type()
)
cdtIfIpv4VerifyUniRpfAcl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv4VerifyUniRpfAcl.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv4VerifyUniRpfAcl.setDescription("This object specifies the name (or number) of the IPv4 ACL used to determine whether the system should permit/deny packets received by the target interface that fail unicast RPF verification. This column is valid only if the 'ipv4VerifyUniRpfAcl' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv4VerifyUniRpfOpts_Type(UnicastRpfOptions):
    """Custom type cdtIfIpv4VerifyUniRpfOpts based on UnicastRpfOptions"""
    defaultBinValue = "0"


_CdtIfIpv4VerifyUniRpfOpts_Type.__name__ = "UnicastRpfOptions"
_CdtIfIpv4VerifyUniRpfOpts_Object = MibTableColumn
cdtIfIpv4VerifyUniRpfOpts = _CdtIfIpv4VerifyUniRpfOpts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 11),
    _CdtIfIpv4VerifyUniRpfOpts_Type()
)
cdtIfIpv4VerifyUniRpfOpts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv4VerifyUniRpfOpts.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv4VerifyUniRpfOpts.setDescription("This object specifies the options that affect how the system performs unicast RPF on IPv4 packets received by the target interface. This column is valid only if the 'ipv4VerifyUniRpfOpts' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6Enable_Type(TruthValue):
    """Custom type cdtIfIpv6Enable based on TruthValue"""
    defaultValue = 2


_CdtIfIpv6Enable_Type.__name__ = "TruthValue"
_CdtIfIpv6Enable_Object = MibTableColumn
cdtIfIpv6Enable = _CdtIfIpv6Enable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 12),
    _CdtIfIpv6Enable_Type()
)
cdtIfIpv6Enable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6Enable.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6Enable.setDescription("This object specifies whether the system processes IPv6 packets received by the target interface. This column is valid only if the 'ipv6Enable' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6SubEnable_Type(TruthValue):
    """Custom type cdtIfIpv6SubEnable based on TruthValue"""
    defaultValue = 2


_CdtIfIpv6SubEnable_Type.__name__ = "TruthValue"
_CdtIfIpv6SubEnable_Object = MibTableColumn
cdtIfIpv6SubEnable = _CdtIfIpv6SubEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 13),
    _CdtIfIpv6SubEnable_Type()
)
cdtIfIpv6SubEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6SubEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6SubEnable.setDescription("This object specifies whether the target interface allows IPv6 subscriber sessions. This column is valid only if the 'ipv6SubEnable' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6TcpMssAdjust_Type(Unsigned32):
    """Custom type cdtIfIpv6TcpMssAdjust based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(500, 1460),
    )


_CdtIfIpv6TcpMssAdjust_Type.__name__ = "Unsigned32"
_CdtIfIpv6TcpMssAdjust_Object = MibTableColumn
cdtIfIpv6TcpMssAdjust = _CdtIfIpv6TcpMssAdjust_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 14),
    _CdtIfIpv6TcpMssAdjust_Type()
)
cdtIfIpv6TcpMssAdjust.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6TcpMssAdjust.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6TcpMssAdjust.setUnits("octets")
if mibBuilder.loadTexts:
    cdtIfIpv6TcpMssAdjust.setDescription("This object specifies the adjustment to the Maximum Segment Size (MSS) of TCP SYN packets received by the target interface contained in IPv6 datagrams. The value '0' cannot be written to an instance of this object. However, it serves as a convenient value when the column is not valid. This column is valid only if the 'ipv6TcpMssAdjust' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6VerifyUniRpf_Type(UnicastRpfType):
    """Custom type cdtIfIpv6VerifyUniRpf based on UnicastRpfType"""
    defaultValue = 3


_CdtIfIpv6VerifyUniRpf_Type.__name__ = "UnicastRpfType"
_CdtIfIpv6VerifyUniRpf_Object = MibTableColumn
cdtIfIpv6VerifyUniRpf = _CdtIfIpv6VerifyUniRpf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 15),
    _CdtIfIpv6VerifyUniRpf_Type()
)
cdtIfIpv6VerifyUniRpf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6VerifyUniRpf.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6VerifyUniRpf.setDescription("This object specifies whether the type of unicast RPF the system performs on IPv6 packets received by the target interface. This column is valid only if the 'ipv6VerifyUniRpf' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6VerifyUniRpfAcl_Type(SnmpAdminString):
    """Custom type cdtIfIpv6VerifyUniRpfAcl based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtIfIpv6VerifyUniRpfAcl_Type.__name__ = "SnmpAdminString"
_CdtIfIpv6VerifyUniRpfAcl_Object = MibTableColumn
cdtIfIpv6VerifyUniRpfAcl = _CdtIfIpv6VerifyUniRpfAcl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 16),
    _CdtIfIpv6VerifyUniRpfAcl_Type()
)
cdtIfIpv6VerifyUniRpfAcl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6VerifyUniRpfAcl.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6VerifyUniRpfAcl.setDescription("This object specifies the name (or number) of the IPv6 ACL used to determine whether the system should permit/deny packets received by the target interface that fail unicast RPF verification. This column is valid only if the 'ipv6VerifyUniRpfAcl' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6VerifyUniRpfOpts_Type(UnicastRpfOptions):
    """Custom type cdtIfIpv6VerifyUniRpfOpts based on UnicastRpfOptions"""
    defaultBinValue = "0"


_CdtIfIpv6VerifyUniRpfOpts_Type.__name__ = "UnicastRpfOptions"
_CdtIfIpv6VerifyUniRpfOpts_Object = MibTableColumn
cdtIfIpv6VerifyUniRpfOpts = _CdtIfIpv6VerifyUniRpfOpts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 17),
    _CdtIfIpv6VerifyUniRpfOpts_Type()
)
cdtIfIpv6VerifyUniRpfOpts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6VerifyUniRpfOpts.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6VerifyUniRpfOpts.setDescription("This object specifies the options that affect how the system performs unicast RPF on IPv6 packets received by the target interface. This column is valid only if the 'ipv6VerifyUniRpfOpts' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdPrefix_Type(InetAddressIPv6):
    """Custom type cdtIfIpv6NdPrefix based on InetAddressIPv6"""
    defaultHexValue = "00000000000000000000000000000000"


_CdtIfIpv6NdPrefix_Type.__name__ = "InetAddressIPv6"
_CdtIfIpv6NdPrefix_Object = MibTableColumn
cdtIfIpv6NdPrefix = _CdtIfIpv6NdPrefix_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 18),
    _CdtIfIpv6NdPrefix_Type()
)
cdtIfIpv6NdPrefix.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPrefix.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPrefix.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPrefix.setDescription("This object specifies the IPv6 network number included in IPv6 router advertisements sent on the target interface. This column is valid only if the 'ipv6NdPrefix' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdPrefixLength_Type(InetAddressPrefixLength):
    """Custom type cdtIfIpv6NdPrefixLength based on InetAddressPrefixLength"""
    defaultValue = 0


_CdtIfIpv6NdPrefixLength_Type.__name__ = "InetAddressPrefixLength"
_CdtIfIpv6NdPrefixLength_Object = MibTableColumn
cdtIfIpv6NdPrefixLength = _CdtIfIpv6NdPrefixLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 19),
    _CdtIfIpv6NdPrefixLength_Type()
)
cdtIfIpv6NdPrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPrefixLength.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPrefixLength.setDescription("This object specifies the length of the IPv6 prefix specified by the corresponding instance of cdtIpv6NdPrefix. This column is valid only if the 'ipv6NdPrefix' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdValidLife_Type(Unsigned32):
    """Custom type cdtIfIpv6NdValidLife based on Unsigned32"""
    defaultValue = 2592000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdtIfIpv6NdValidLife_Type.__name__ = "Unsigned32"
_CdtIfIpv6NdValidLife_Object = MibTableColumn
cdtIfIpv6NdValidLife = _CdtIfIpv6NdValidLife_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 20),
    _CdtIfIpv6NdValidLife_Type()
)
cdtIfIpv6NdValidLife.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdValidLife.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdValidLife.setUnits("seconds")
if mibBuilder.loadTexts:
    cdtIfIpv6NdValidLife.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdValidLife.setDescription("This object specifies the interval that the system advertises the IPv6 prefix (i.e., the corresponding instance of cdtIfIpv6NdPrefix) as 'valid' for IPv6 router advertisements sent on the target interface. This column is valid only if the 'ipv6NdValidLife' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdPreferredLife_Type(Unsigned32):
    """Custom type cdtIfIpv6NdPreferredLife based on Unsigned32"""
    defaultValue = 604800

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdtIfIpv6NdPreferredLife_Type.__name__ = "Unsigned32"
_CdtIfIpv6NdPreferredLife_Object = MibTableColumn
cdtIfIpv6NdPreferredLife = _CdtIfIpv6NdPreferredLife_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 21),
    _CdtIfIpv6NdPreferredLife_Type()
)
cdtIfIpv6NdPreferredLife.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPreferredLife.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPreferredLife.setUnits("seconds")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPreferredLife.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdPreferredLife.setDescription("This object specifies the interval that the system advertises the IPv6 prefix (i.e., the corresponding instance of cdtIfIpv6NdPrefix) as 'preferred' for IPv6 router advertisements sent on the target interface. This column is valid only if the 'ipv6NdPreferredLife' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdOpts_Type(Bits):
    """Custom type cdtIfIpv6NdOpts based on Bits"""
    defaultBinValue = "1111"

    namedValues = NamedValues(
        *(("advertise", 0),
          ("onlink", 1),
          ("router", 2),
          ("autoConfig", 3),
          ("advertisementInterval", 4),
          ("managedConfigFlag", 5),
          ("otherConfigFlag", 6),
          ("framedIpv6Prefix", 7),
          ("raSuppress", 8))
    )

_CdtIfIpv6NdOpts_Type.__name__ = "Bits"
_CdtIfIpv6NdOpts_Object = MibTableColumn
cdtIfIpv6NdOpts = _CdtIfIpv6NdOpts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 22),
    _CdtIfIpv6NdOpts_Type()
)
cdtIfIpv6NdOpts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdOpts.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdOpts.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdOpts.setDescription("This object specifies options that affect advertisements sent on the target interface: 'advertise' This option specifies that the system should advertise the IPv6 prefix (i.e., the corresponding instance of cdtIfIpv6NdPrefix). 'onlink' This option specifies that the IPv6 prefix has been assigned to a link. If set to '0', the system advertises the IPv6 prefix as 'offlink'. 'router' This option indicates that the router will send the full router address and not set the 'R' bit in prefix advertisements. 'autoConfig' This option indicates to hosts on the local link that the specified prefix supports IPv6 auto-configuration. 'advertisementInterval' This option specifies the advertisement interval option in router advertisements sent on the target interface. 'managedConfigFlag' This option causes the system to set the 'managed address configuration flag' in router advertisements sent on the target interface. 'otherConfigFlag' This option causes the system to set the 'other stateful configuration' flag in router advertisements sent on the target interface. 'frameIpv6Prefix' This option causes the system to add the prefix in a received RADIUS framed IPv6 prefix attribute to the target interface's neighbor discovery prefix queue and includes it in router advertisements sent on the target interface. 'raSupress' This option suppresses the transmission of router advertisements on the target interface. This column is valid only if the 'ipv6NdOpts' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdDadAttempts_Type(Unsigned32):
    """Custom type cdtIfIpv6NdDadAttempts based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 600),
    )


_CdtIfIpv6NdDadAttempts_Type.__name__ = "Unsigned32"
_CdtIfIpv6NdDadAttempts_Object = MibTableColumn
cdtIfIpv6NdDadAttempts = _CdtIfIpv6NdDadAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 23),
    _CdtIfIpv6NdDadAttempts_Type()
)
cdtIfIpv6NdDadAttempts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdDadAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdDadAttempts.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdDadAttempts.setDescription("This object specifies the number of consecutive neighbor solitication messages the system sends on the target interface while performing duplicate address detection on unicast IPv6 addresses on the target interface. The value '0' disables duplicate address detection on the target interface. This column is valid only if the 'ipv6NdDadAttempts' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdNsInterval_Type(Unsigned32):
    """Custom type cdtIfIpv6NdNsInterval based on Unsigned32"""
    defaultValue = 1000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1000, 3600000),
    )


_CdtIfIpv6NdNsInterval_Type.__name__ = "Unsigned32"
_CdtIfIpv6NdNsInterval_Object = MibTableColumn
cdtIfIpv6NdNsInterval = _CdtIfIpv6NdNsInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 24),
    _CdtIfIpv6NdNsInterval_Type()
)
cdtIfIpv6NdNsInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdNsInterval.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdNsInterval.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdtIfIpv6NdNsInterval.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdNsInterval.setDescription("This object specifies the interval between neighbor solicitation retransmissions on the target interface. This column is valid only if the 'ipv6NdNsIntervals' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdReachableTime_Type(Unsigned32):
    """Custom type cdtIfIpv6NdReachableTime based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdtIfIpv6NdReachableTime_Type.__name__ = "Unsigned32"
_CdtIfIpv6NdReachableTime_Object = MibTableColumn
cdtIfIpv6NdReachableTime = _CdtIfIpv6NdReachableTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 25),
    _CdtIfIpv6NdReachableTime_Type()
)
cdtIfIpv6NdReachableTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdReachableTime.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdReachableTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cdtIfIpv6NdReachableTime.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdReachableTime.setDescription("This object specifies the amount of time the system considers a neighbor of the target interface reachable after a reachability confirmation event has occurred. The value '0' disables neighbor reachability detection on the target interface. This column is valid only if the 'ipv6NdReachable' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdRaIntervalUnits_Type(Integer32):
    """Custom type cdtIfIpv6NdRaIntervalUnits based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("seconds", 1),
          ("milliseconds", 2))
    )


_CdtIfIpv6NdRaIntervalUnits_Type.__name__ = "Integer32"
_CdtIfIpv6NdRaIntervalUnits_Object = MibTableColumn
cdtIfIpv6NdRaIntervalUnits = _CdtIfIpv6NdRaIntervalUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 26),
    _CdtIfIpv6NdRaIntervalUnits_Type()
)
cdtIfIpv6NdRaIntervalUnits.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaIntervalUnits.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaIntervalUnits.setDescription("This object specifies the units of time for the corresponding instances of cdtIfIpv6NdRaIntervalMin and cdtIfIpv6NdRaIntervalMax. This column is valid only if the 'ipv6NdRaInterval' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdRaIntervalMax_Type(Unsigned32):
    """Custom type cdtIfIpv6NdRaIntervalMax based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdtIfIpv6NdRaIntervalMax_Type.__name__ = "Unsigned32"
_CdtIfIpv6NdRaIntervalMax_Object = MibTableColumn
cdtIfIpv6NdRaIntervalMax = _CdtIfIpv6NdRaIntervalMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 27),
    _CdtIfIpv6NdRaIntervalMax_Type()
)
cdtIfIpv6NdRaIntervalMax.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaIntervalMax.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaIntervalMax.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaIntervalMax.setDescription("This object specifies the maximum interval between IPv6 router advertisements sent on the target interface. The value '0' cannot be written to an instance of this object. However, it serves as a convenient value when the column is not valid. This column is valid only if the 'ipv6NdRaInterval' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdRaIntervalMin_Type(Unsigned32):
    """Custom type cdtIfIpv6NdRaIntervalMin based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdtIfIpv6NdRaIntervalMin_Type.__name__ = "Unsigned32"
_CdtIfIpv6NdRaIntervalMin_Object = MibTableColumn
cdtIfIpv6NdRaIntervalMin = _CdtIfIpv6NdRaIntervalMin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 28),
    _CdtIfIpv6NdRaIntervalMin_Type()
)
cdtIfIpv6NdRaIntervalMin.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaIntervalMin.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaIntervalMin.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaIntervalMin.setDescription("This object specifies the minimum interval between IPv6 router advertisements sent on the target interface. The value of this column has the following restrictions: 1) This value cannot be less than 75% of the value specified for cdtIfIpv6NdRaIntervalMax. 2) If the corresponding instance of cdtIfIpv6NdRaIntervalUnits is 'seconds', then this value cannot be less than '3'. 3) If the corresponding instance of cdtIfIpv6NdRaIntervalUnits is 'milliseconds', then this value cannot be less than '30'. If the target interface template does not specify this value, then the system automatically assumes a minimum interval that is 75% of the corresponding instance of cdtIfIpv6NdRaIntervalMax. The value '0' cannot be written to an instance of this object. However, it serves as a convenient value when the column is not valid. This column is valid only if the 'ipv6NdRaInterval' bit of the corresponding instance of cdtIfValid is '1'.")


class _CdtIfIpv6NdRaLife_Type(Unsigned32):
    """Custom type cdtIfIpv6NdRaLife based on Unsigned32"""
    defaultValue = 1800

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdtIfIpv6NdRaLife_Type.__name__ = "Unsigned32"
_CdtIfIpv6NdRaLife_Object = MibTableColumn
cdtIfIpv6NdRaLife = _CdtIfIpv6NdRaLife_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 29),
    _CdtIfIpv6NdRaLife_Type()
)
cdtIfIpv6NdRaLife.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaLife.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaLife.setUnits("seconds")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaLife.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRaLife.setDescription("This object specifies the router lifetime value in IPv6 router advertisements sent on the target interface. The value '0' specifies that neighbors should not consider the router as a default router.")


class _CdtIfIpv6NdRouterPreference_Type(Integer32):
    """Custom type cdtIfIpv6NdRouterPreference based on Integer32"""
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
        *(("high", 1),
          ("medium", 2),
          ("low", 3))
    )


_CdtIfIpv6NdRouterPreference_Type.__name__ = "Integer32"
_CdtIfIpv6NdRouterPreference_Object = MibTableColumn
cdtIfIpv6NdRouterPreference = _CdtIfIpv6NdRouterPreference_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 2, 1, 1, 30),
    _CdtIfIpv6NdRouterPreference_Type()
)
cdtIfIpv6NdRouterPreference.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRouterPreference.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRouterPreference.setReference("T. Narten, E. Nordmark, W. Simpson, H. Soliman, 'Neighbor Discovery for IP version 6 (IPv6)', RFC-4861, September 2007.")
if mibBuilder.loadTexts:
    cdtIfIpv6NdRouterPreference.setDescription("This object specifies the Default Router Preference (DRP) for the router on the target interface. This column is valid only if the 'ipv6NdRouterPreference' bit of the corresponding instance of cdtIfValid is '1'.")
_CdtPpp_ObjectIdentity = ObjectIdentity
cdtPpp = _CdtPpp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3)
)
_CdtPppTemplateTable_Object = MibTable
cdtPppTemplateTable = _CdtPppTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cdtPppTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppTemplateTable.setDescription("This table contains attributes relating to PPP connection configuration. This table has a sparse-dependent relationship on the cdtTemplateTable, containing a row for each dynamic template having a cdtTemplateType of one of the following values: 'derived' 'ppp'")
_CdtPppTemplateEntry_Object = MibTableRow
cdtPppTemplateEntry = _CdtPppTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1)
)
cdtPppTemplateEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateName"),
)
if mibBuilder.loadTexts:
    cdtPppTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppTemplateEntry.setDescription("An entry containing attributes relating to PPP connection configuration. The system automatically creates an entry when the system or the EMS/NMS creates a row in the cdtTemplateTable with a cdtTemplateType of one of the following values: 'derived' 'ppp' Likewise, the system automatically destroys an entry when the system or the EMS/NMS destroys the corresponding row in the cdtTemplateTable.")


class _CdtPppValid_Type(Bits):
    """Custom type cdtPppValid based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("valid", 0),
          ("accounting", 1),
          ("authentication", 2),
          ("autthenticationMethods", 3),
          ("authorization", 4),
          ("loopbackIgnore", 5),
          ("maxBadAuth", 6),
          ("maxConfigure", 7),
          ("maxFailure", 8),
          ("maxTerminate", 9),
          ("timeoutAuthentication", 10),
          ("timeoutRetry", 11),
          ("chapOpts", 12),
          ("chapHostname", 13),
          ("chapPassword", 14),
          ("msChapV1Opts", 15),
          ("msChapV1Hostname", 16),
          ("msChapV1Password", 17),
          ("msChapV2Opts", 18),
          ("msChapV2Hostname", 19),
          ("msChapV2Password", 20),
          ("papOpts", 21),
          ("papUsername", 22),
          ("papPassword", 23),
          ("eapOpts", 24),
          ("eapIdentity", 25),
          ("eapPassword", 26),
          ("ipcpAddrOption", 27),
          ("ipcpDnsOption", 28),
          ("ipcpDnsPrimary", 29),
          ("ipcpDnsSecondary", 30),
          ("ipcpWinsOption", 31),
          ("ipcpWinsPrimary", 32),
          ("ipcpWinsSecondary", 33),
          ("ipcpMaskOption", 34),
          ("ipcpMask", 35),
          ("peerDefIpAddrOpts", 36),
          ("peerDefIpAddrSrc", 37),
          ("peerDefIpAddr", 38))
    )

_CdtPppValid_Type.__name__ = "Bits"
_CdtPppValid_Object = MibTableColumn
cdtPppValid = _CdtPppValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 1),
    _CdtPppValid_Type()
)
cdtPppValid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppValid.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppValid.setDescription("This object specifies which attributes in the dynamic template have been configured to valid values. Each bit in this bit string corresponds to a column in this table. If the bit is '0', then the value of the corresponding column is not valid. If the bit is '1', then the value of the corresponding column has been configured to a valid value. The following list specifies the mappings between bits and the columns: accounting => cdtPppAccounting authentication => cdtPppAuthentication authenticationMethods => cdtPppAuthenticationMethods authorization => cdtPppAuthorization loopbackIgnore => cdtPppLoopbackIgnore maxBadAuth => cdtPppMaxBadAuth maxConfigure => cdtPppMaxConfigure maxFailure => cdtPppMaxFailure maxTerminate => cdtPppMaxTerminate timeoutAuthentication => cdtPppTimeoutAuthentication timeoutRetry => cdtPppTimeoutRetry chapOpts => cdtPppChapOpts chapHostname => cdtPppChapHostname chapPassword => cdtPppChapPassword msChapV1Opts => cdtPppMsChapV1Opts msChapV1Hostname => cdtPppMsChapV1Hostname msChapV1Password => cdtPppMsChapV1Password msChapV2Opts => cdtPppMsChapV2Opts msChapV2Hostname => cdtPppMsChapV2Hostname msChapV2Password => cdtPppMsChapV2Password papOpts => cdtPppPapOpts papSentUsername => cdtPppPapUsername papSentPassword => cdtPppPapPassword eapOpts => cdtPppEapOpts eapIdentity => cdtPppEapIdentity eapPassword => cdtPppEapPassword ipcpAddrOption => cdtPppIpcpAddrOption ipcpDnsOption => cdtPppIpcpDnsOption ipcpDnsPrimary => cdtPppIpcpDnsPrimary ipcpDnsSecondary => cdtPppIpcpDnsSecondary ipcpWinsOption => cdtPppIpcpWinsOption ipcpWinsPrimary => cdtPppIpcpWinsPrimary ipcpWinsSecondary => cdtPppIpcpWinsSecondary ipcpMaskOption => cdtPppIpcpMaskOption ipcpMask => cdtPppIpcpMask peerDefIpAddrOpts => cdtPppPeerOpts peerDefIpAddrSrc => cdtPppPeerDefIpAddrSrc peerDefIpAddr => cdtPppPeerDefIpAddr")


class _CdtPppAccounting_Type(TruthValue):
    """Custom type cdtPppAccounting based on TruthValue"""
    defaultValue = 2


_CdtPppAccounting_Type.__name__ = "TruthValue"
_CdtPppAccounting_Object = MibTableColumn
cdtPppAccounting = _CdtPppAccounting_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 2),
    _CdtPppAccounting_Type()
)
cdtPppAccounting.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppAccounting.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppAccounting.setDescription("This object specifies whether the system applies accounting services to the target PPP connection. This column is valid only if the 'accounting' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppAuthentication_Type(Bits):
    """Custom type cdtPppAuthentication based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("chap", 0),
          ("msChap", 1),
          ("msChapV2", 2),
          ("pap", 3),
          ("eap", 4),
          ("optional", 5),
          ("callin", 6),
          ("oneTime", 7))
    )

_CdtPppAuthentication_Type.__name__ = "Bits"
_CdtPppAuthentication_Object = MibTableColumn
cdtPppAuthentication = _CdtPppAuthentication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 3),
    _CdtPppAuthentication_Type()
)
cdtPppAuthentication.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppAuthentication.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppAuthentication.setDescription("This object specifies authentication services applied to a target PPP connection and other options affecting authentication services: 'chap' This option enables the Challenge Handshake Protocol (CHAP) on a target PPP connection. 'msChap' This option enables Microsoft's CHAP on a target PPP connection. 'msChapV2' This option enables version 2 of Microsoft's CHAP on a target PPP connection. 'pap' This option enables Password Authentication Protocol (PAP) on a target PPP connection. 'eap' This option enables Extensible Authentication Protocol (EAP) on a target PPP connection. 'optional' This option specifies that the system accepts the connection even if the peer of a target PPP connection refuses to accept the authentication methods the system has requested. 'callin' This option specifies that authentication should only happen for incoming calls. 'oneTime' This option specifies that the system accepts the username and password in the username field of authentication responses received on a target PPP connection. This column is valid only if the 'authentication' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppAuthenticationMethods_Type(SnmpAdminString):
    """Custom type cdtPppAuthenticationMethods based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppAuthenticationMethods_Type.__name__ = "SnmpAdminString"
_CdtPppAuthenticationMethods_Object = MibTableColumn
cdtPppAuthenticationMethods = _CdtPppAuthenticationMethods_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 4),
    _CdtPppAuthenticationMethods_Type()
)
cdtPppAuthenticationMethods.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppAuthenticationMethods.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppAuthenticationMethods.setDescription("This object specifies the name of a list of authentication methods used on a target PPP connection. If the template does not include this attribute, then the system uses the default method list. This column is valid only if the 'authentication' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppAuthorization_Type(TruthValue):
    """Custom type cdtPppAuthorization based on TruthValue"""
    defaultValue = 2


_CdtPppAuthorization_Type.__name__ = "TruthValue"
_CdtPppAuthorization_Object = MibTableColumn
cdtPppAuthorization = _CdtPppAuthorization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 5),
    _CdtPppAuthorization_Type()
)
cdtPppAuthorization.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppAuthorization.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppAuthorization.setDescription("This object specifies whether the system applies authorization services to a target PPP connection. This column is valid only if the 'authorization' bit of the corresponding instance of cditPppValid is '1'.")


class _CdtPppLoopbackIgnore_Type(TruthValue):
    """Custom type cdtPppLoopbackIgnore based on TruthValue"""
    defaultValue = 2


_CdtPppLoopbackIgnore_Type.__name__ = "TruthValue"
_CdtPppLoopbackIgnore_Object = MibTableColumn
cdtPppLoopbackIgnore = _CdtPppLoopbackIgnore_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 6),
    _CdtPppLoopbackIgnore_Type()
)
cdtPppLoopbackIgnore.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppLoopbackIgnore.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppLoopbackIgnore.setReference("W. Simpson, 'The Point-to-Point Protocol (PPP)', RFC-1661, July 1994.")
if mibBuilder.loadTexts:
    cdtPppLoopbackIgnore.setDescription("This object specifies whether the system ignores loopback on a target PPP connection. When the system ignores loopback, loopback detection is disabled. This column is valid only if the 'loopbackIgnore' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMaxBadAuth_Type(Unsigned32):
    """Custom type cdtPppMaxBadAuth based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CdtPppMaxBadAuth_Type.__name__ = "Unsigned32"
_CdtPppMaxBadAuth_Object = MibTableColumn
cdtPppMaxBadAuth = _CdtPppMaxBadAuth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 7),
    _CdtPppMaxBadAuth_Type()
)
cdtPppMaxBadAuth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMaxBadAuth.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMaxBadAuth.setDescription("This object specifies the number of authentication failures allowed by the system before a target PPP connection is reset. The value '0' cannot be written to an instance of this object. However, it serves as a convenient value when the column is not valid. This column is valid only if the 'maxBadAuth' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMaxConfigure_Type(Unsigned32):
    """Custom type cdtPppMaxConfigure based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdtPppMaxConfigure_Type.__name__ = "Unsigned32"
_CdtPppMaxConfigure_Object = MibTableColumn
cdtPppMaxConfigure = _CdtPppMaxConfigure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 8),
    _CdtPppMaxConfigure_Type()
)
cdtPppMaxConfigure.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMaxConfigure.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMaxConfigure.setReference("W. Simpson, 'The Point-to-Point Protocol (PPP)', RFC-1661, July 1994.")
if mibBuilder.loadTexts:
    cdtPppMaxConfigure.setDescription("This object specifies the number of unacknowledged Configure-Request messages a target PPP connection can send before the system abandons LCP or NCP negotiations. This column is valid only if the 'maxConfigure' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMaxFailure_Type(Unsigned32):
    """Custom type cdtPppMaxFailure based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdtPppMaxFailure_Type.__name__ = "Unsigned32"
_CdtPppMaxFailure_Object = MibTableColumn
cdtPppMaxFailure = _CdtPppMaxFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 9),
    _CdtPppMaxFailure_Type()
)
cdtPppMaxFailure.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMaxFailure.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMaxFailure.setReference("W. Simpson, 'The Point-to-Point Protocol (PPP)', RFC-1661, July 1994.")
if mibBuilder.loadTexts:
    cdtPppMaxFailure.setDescription("This object specifies the number of Configure-Nak messages a target PPP connection can receive before the system abandons LCP or NCP negotiations. This column is valid only if the 'maxFailure' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMaxTerminate_Type(Unsigned32):
    """Custom type cdtPppMaxTerminate based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdtPppMaxTerminate_Type.__name__ = "Unsigned32"
_CdtPppMaxTerminate_Object = MibTableColumn
cdtPppMaxTerminate = _CdtPppMaxTerminate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 10),
    _CdtPppMaxTerminate_Type()
)
cdtPppMaxTerminate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMaxTerminate.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMaxTerminate.setReference("W. Simpson, 'The Point-to-Point Protocol (PPP)', RFC-1661, July 1994.")
if mibBuilder.loadTexts:
    cdtPppMaxTerminate.setDescription("This object specifies the number of unacknowledged Terminate-Request messages a target PPP connection can send before the system abandons LCP or NCP negotiations. This column is valid only if the 'maxTerminate' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppTimeoutAuthentication_Type(Unsigned32):
    """Custom type cdtPppTimeoutAuthentication based on Unsigned32"""
    defaultValue = 10

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CdtPppTimeoutAuthentication_Type.__name__ = "Unsigned32"
_CdtPppTimeoutAuthentication_Object = MibTableColumn
cdtPppTimeoutAuthentication = _CdtPppTimeoutAuthentication_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 11),
    _CdtPppTimeoutAuthentication_Type()
)
cdtPppTimeoutAuthentication.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppTimeoutAuthentication.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppTimeoutAuthentication.setUnits("seconds")
if mibBuilder.loadTexts:
    cdtPppTimeoutAuthentication.setDescription("This objects specifies the maximum time the system will wait for a response to an authentication request on a target PPP connection. This column is valid only if the 'timeoutAuthentication' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppTimeoutRetry_Type(Unsigned32):
    """Custom type cdtPppTimeoutRetry based on Unsigned32"""
    defaultValue = 3

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CdtPppTimeoutRetry_Type.__name__ = "Unsigned32"
_CdtPppTimeoutRetry_Object = MibTableColumn
cdtPppTimeoutRetry = _CdtPppTimeoutRetry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 12),
    _CdtPppTimeoutRetry_Type()
)
cdtPppTimeoutRetry.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppTimeoutRetry.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppTimeoutRetry.setUnits("seconds")
if mibBuilder.loadTexts:
    cdtPppTimeoutRetry.setReference("W. Simpson, 'The Point-to-Point Protocol (PPP)', RFC-1661, July 1994.")
if mibBuilder.loadTexts:
    cdtPppTimeoutRetry.setDescription("This objects specifies the maximum time the system will wait for a response to a PPP control packets on a target PPP connection. This column is valid only if the 'timeoutRetry' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppChapOpts_Type(Bits):
    """Custom type cdtPppChapOpts based on Bits"""
    defaultBinValue = "001"

    namedValues = NamedValues(
        *(("refuse", 0),
          ("callin", 1),
          ("wait", 2),
          ("encrypted", 3))
    )

_CdtPppChapOpts_Type.__name__ = "Bits"
_CdtPppChapOpts_Object = MibTableColumn
cdtPppChapOpts = _CdtPppChapOpts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 13),
    _CdtPppChapOpts_Type()
)
cdtPppChapOpts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppChapOpts.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppChapOpts.setReference("W. Simpson, 'PPP Challenge Handshake Authentication Protocol (CHAP)', RFC-1994, August 1996.")
if mibBuilder.loadTexts:
    cdtPppChapOpts.setDescription("This object specifies how the system processes the CHAP on a target PPP connection: 'refuse' This option specifies that the system should refuse CHAP requests from peers of a target PPP connection. 'callin' This option specifies that the system should only refuse CHAP requests for incoming calls on a target PPP connection. This option is only relevant if the 'refuse' option is set to '1'. 'wait' This option delays CHAP authentication until after the peer of a target PPP connection has authenticated itself to the system. 'encrypted' This option specifies that the value specified by the corresponding instance of cdtPppChapPassword is already encrypted. This column is valid only if the 'chapOpts' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppChapHostname_Type(SnmpAdminString):
    """Custom type cdtPppChapHostname based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppChapHostname_Type.__name__ = "SnmpAdminString"
_CdtPppChapHostname_Object = MibTableColumn
cdtPppChapHostname = _CdtPppChapHostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 14),
    _CdtPppChapHostname_Type()
)
cdtPppChapHostname.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppChapHostname.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppChapHostname.setReference("W. Simpson, 'PPP Challenge Handshake Authentication Protocol (CHAP)', RFC-1994, August 1996.")
if mibBuilder.loadTexts:
    cdtPppChapHostname.setDescription("This object specifies the hostname sent in a CHAP response on a target PPP connection. If the template does not include this attribute, then the system uses its assigned hostname. This column is valid only if the 'chapHostname' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppChapPassword_Type(SnmpAdminString):
    """Custom type cdtPppChapPassword based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppChapPassword_Type.__name__ = "SnmpAdminString"
_CdtPppChapPassword_Object = MibTableColumn
cdtPppChapPassword = _CdtPppChapPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 15),
    _CdtPppChapPassword_Type()
)
cdtPppChapPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppChapPassword.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppChapPassword.setReference("W. Simpson, 'PPP Challenge Handshake Authentication Protocol (CHAP)', RFC-1994, August 1996.")
if mibBuilder.loadTexts:
    cdtPppChapPassword.setDescription("This object specifies the password used to construct a CHAP response on the target PPP connection. This column is valid only if the 'chapPassword' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMsChapV1Opts_Type(Bits):
    """Custom type cdtPppMsChapV1Opts based on Bits"""
    defaultBinValue = "001"

    namedValues = NamedValues(
        *(("refuse", 0),
          ("callin", 1),
          ("wait", 2),
          ("encrypted", 3))
    )

_CdtPppMsChapV1Opts_Type.__name__ = "Bits"
_CdtPppMsChapV1Opts_Object = MibTableColumn
cdtPppMsChapV1Opts = _CdtPppMsChapV1Opts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 16),
    _CdtPppMsChapV1Opts_Type()
)
cdtPppMsChapV1Opts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMsChapV1Opts.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMsChapV1Opts.setReference("G. Zorn, S. Cobb, 'Microsoft PPP CHAP Extensions', RFC-2433, October 1998.")
if mibBuilder.loadTexts:
    cdtPppMsChapV1Opts.setDescription("This object specifies how the system processes version 1 of Microsoft CHAP on a target PPP connection: 'refuse' This option specifies that the system should refuse Microsoft CHAP (v1) requests from peers of a target PPP connection. 'callin' This option specifies that the system should only refuse Microsoft CHAP (v1) requests for incoming calls on a target PPP connection. This option is only relevant if the 'refuse' option is set to '1'. 'wait' This option delays Microsoft CHAP (v1) authentication until after the peer of a target PPP connection has authenticated itself to the system. 'encrypted' This option specifies that the value specified by the corresponding instance of cdtPppMsChapV1Password is already encrypted. This column is valid only if the 'msChapV1Opts' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMsChapV1Hostname_Type(SnmpAdminString):
    """Custom type cdtPppMsChapV1Hostname based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppMsChapV1Hostname_Type.__name__ = "SnmpAdminString"
_CdtPppMsChapV1Hostname_Object = MibTableColumn
cdtPppMsChapV1Hostname = _CdtPppMsChapV1Hostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 17),
    _CdtPppMsChapV1Hostname_Type()
)
cdtPppMsChapV1Hostname.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMsChapV1Hostname.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMsChapV1Hostname.setReference("G. Zorn, S. Cobb, 'Microsoft PPP CHAP Extensions', RFC-2433, October 1998.")
if mibBuilder.loadTexts:
    cdtPppMsChapV1Hostname.setDescription("This object specifies the hostname sent in a Microsoft CHAP (v1) response on a target PPP connection. If the template does not include this attribute, then the system uses its assigned hostname. This column is valid only if the 'msChapV1Hostname' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMsChapV1Password_Type(SnmpAdminString):
    """Custom type cdtPppMsChapV1Password based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppMsChapV1Password_Type.__name__ = "SnmpAdminString"
_CdtPppMsChapV1Password_Object = MibTableColumn
cdtPppMsChapV1Password = _CdtPppMsChapV1Password_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 18),
    _CdtPppMsChapV1Password_Type()
)
cdtPppMsChapV1Password.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMsChapV1Password.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMsChapV1Password.setReference("G. Zorn, S. Cobb, 'Microsoft PPP CHAP Extensions', RFC-2433, October 1998.")
if mibBuilder.loadTexts:
    cdtPppMsChapV1Password.setDescription("This object specifies the password used to construct a Microsoft CHAP (v1) response on a target PPP connection. This column is valid only if the 'msChapV1Password' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMsChapV2Opts_Type(Bits):
    """Custom type cdtPppMsChapV2Opts based on Bits"""
    defaultBinValue = "001"

    namedValues = NamedValues(
        *(("refuse", 0),
          ("callin", 1),
          ("wait", 2),
          ("encrypted", 3))
    )

_CdtPppMsChapV2Opts_Type.__name__ = "Bits"
_CdtPppMsChapV2Opts_Object = MibTableColumn
cdtPppMsChapV2Opts = _CdtPppMsChapV2Opts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 19),
    _CdtPppMsChapV2Opts_Type()
)
cdtPppMsChapV2Opts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMsChapV2Opts.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMsChapV2Opts.setReference("G. Zorn, 'Microsoft PPP CHAP Extensions, Version 2', RFC-2759, January 2000.")
if mibBuilder.loadTexts:
    cdtPppMsChapV2Opts.setDescription("This object specifies how the system processes version 2 of Microsoft CHAP on a target PPP connection: 'refuse' This option specifies that the system should refuse Microsoft CHAP (v2) requests from peers of a target PPP connection. 'callin' This option specifies that the system should only refuse Microsoft CHAP (v2) requests for incoming calls on a target PPP connection. This option is only relevant if the 'refuse' option is set to '1'. 'wait' This option delays Microsoft CHAP (v2) authentication until after the peer of a target PPP connection has authenticated itself to the system. 'encrypted' This option specifies that the value specified by the corresponding instance of cdtPppMsChapV2Password is already encrypted. This column is valid only if the 'msChapV2Opts' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMsChapV2Hostname_Type(SnmpAdminString):
    """Custom type cdtPppMsChapV2Hostname based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppMsChapV2Hostname_Type.__name__ = "SnmpAdminString"
_CdtPppMsChapV2Hostname_Object = MibTableColumn
cdtPppMsChapV2Hostname = _CdtPppMsChapV2Hostname_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 20),
    _CdtPppMsChapV2Hostname_Type()
)
cdtPppMsChapV2Hostname.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMsChapV2Hostname.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMsChapV2Hostname.setReference("G. Zorn, 'Microsoft PPP CHAP Extensions, Version 2', RFC-2759, January 2000.")
if mibBuilder.loadTexts:
    cdtPppMsChapV2Hostname.setDescription("This object specifies the hostname sent in a Microsoft CHAP (v2) response on a target PPP connection. If the template does not include this attribute, then the system uses its assigned hostname. This column is valid only if the 'msChapV2Hostname' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppMsChapV2Password_Type(SnmpAdminString):
    """Custom type cdtPppMsChapV2Password based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppMsChapV2Password_Type.__name__ = "SnmpAdminString"
_CdtPppMsChapV2Password_Object = MibTableColumn
cdtPppMsChapV2Password = _CdtPppMsChapV2Password_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 21),
    _CdtPppMsChapV2Password_Type()
)
cdtPppMsChapV2Password.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppMsChapV2Password.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppMsChapV2Password.setReference("G. Zorn, 'Microsoft PPP CHAP Extensions, Version 2', RFC-2759, January 2000.")
if mibBuilder.loadTexts:
    cdtPppMsChapV2Password.setDescription("This object specifies the password used to construct a Microsoft CHAP (v2) response on a target PPP connection. This column is valid only if the 'msChapV2Password' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppPapOpts_Type(Bits):
    """Custom type cdtPppPapOpts based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("refuse", 0),
          ("encrypted", 1))
    )

_CdtPppPapOpts_Type.__name__ = "Bits"
_CdtPppPapOpts_Object = MibTableColumn
cdtPppPapOpts = _CdtPppPapOpts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 22),
    _CdtPppPapOpts_Type()
)
cdtPppPapOpts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppPapOpts.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPapOpts.setReference("B. Lloyd and W. Simpson, 'PPP Authentication Protocols', RFC-1334, October 1992.")
if mibBuilder.loadTexts:
    cdtPppPapOpts.setDescription("This object specifies how the system processes the PAP on a target PPP connection: 'refuse' This option specifies that the system should refuse PAP requests from peers of a target PPP connection. 'encrypted' This option specifies that the value specified by the corresponding instance of cdtPppPapSentPassword is already encrypted. This column is valid only if the 'papOpts' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppPapUsername_Type(SnmpAdminString):
    """Custom type cdtPppPapUsername based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppPapUsername_Type.__name__ = "SnmpAdminString"
_CdtPppPapUsername_Object = MibTableColumn
cdtPppPapUsername = _CdtPppPapUsername_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 23),
    _CdtPppPapUsername_Type()
)
cdtPppPapUsername.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppPapUsername.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPapUsername.setReference("B. Lloyd and W. Simpson, 'PPP Authentication Protocols', RFC-1334, October 1992.")
if mibBuilder.loadTexts:
    cdtPppPapUsername.setDescription("This object specifies the username sent in a PAP response on a target PPP connection. This column is valid only if the 'papUsername' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppPapPassword_Type(SnmpAdminString):
    """Custom type cdtPppPapPassword based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppPapPassword_Type.__name__ = "SnmpAdminString"
_CdtPppPapPassword_Object = MibTableColumn
cdtPppPapPassword = _CdtPppPapPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 24),
    _CdtPppPapPassword_Type()
)
cdtPppPapPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppPapPassword.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPapPassword.setReference("B. Lloyd and W. Simpson, 'PPP Authentication Protocols', RFC-1334, October 1992.")
if mibBuilder.loadTexts:
    cdtPppPapPassword.setDescription("This object specifies the username used to construct a PAP response on a target PPP connection. This column is valid only if the 'papPassword' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppEapOpts_Type(Bits):
    """Custom type cdtPppEapOpts based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("refuse", 0),
          ("callin", 1),
          ("wait", 2),
          ("local", 3))
    )

_CdtPppEapOpts_Type.__name__ = "Bits"
_CdtPppEapOpts_Object = MibTableColumn
cdtPppEapOpts = _CdtPppEapOpts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 25),
    _CdtPppEapOpts_Type()
)
cdtPppEapOpts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppEapOpts.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppEapOpts.setReference("B. Aboba, L. Blunk, J. Vollbrecht, J. Carlson, and H. Levkowetz, 'Extensible Authentication Protocol (EAP)', RFC-3748, June 2004.")
if mibBuilder.loadTexts:
    cdtPppEapOpts.setDescription("This object specifies how the system processes the EAP on a target PPP connection: 'refuse' This option specifies that the system should refuse EAP requests from peers of a target PPP connection. 'callin' This option specifies that the system should only refuse EAP requests for incoming calls on a target PPP connection. This option is only relevant if the 'refuse' option is set to '1'. 'wait' This option delays EAP authentication until after the peer of a target PPP connection has authenticated itself to the system. 'local' This option specifies that the system should locally authenticate the peer of a target PPP connection, rather than acting as a proxy to an external AAA server. This column is valid only if the 'eapOpts' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppEapIdentity_Type(SnmpAdminString):
    """Custom type cdtPppEapIdentity based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppEapIdentity_Type.__name__ = "SnmpAdminString"
_CdtPppEapIdentity_Object = MibTableColumn
cdtPppEapIdentity = _CdtPppEapIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 26),
    _CdtPppEapIdentity_Type()
)
cdtPppEapIdentity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppEapIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppEapIdentity.setReference("B. Aboba, L. Blunk, J. Vollbrecht, J. Carlson, and H. Levkowetz, 'Extensible Authentication Protocol (EAP)', RFC-3748, June 2004.")
if mibBuilder.loadTexts:
    cdtPppEapIdentity.setDescription("This object specifies the identity sent in an EAP response on a target PPP connection. This column is valid only if the 'eapIdentity' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppEapPassword_Type(SnmpAdminString):
    """Custom type cdtPppEapPassword based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppEapPassword_Type.__name__ = "SnmpAdminString"
_CdtPppEapPassword_Object = MibTableColumn
cdtPppEapPassword = _CdtPppEapPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 27),
    _CdtPppEapPassword_Type()
)
cdtPppEapPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppEapPassword.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppEapPassword.setReference("B. Aboba, L. Blunk, J. Vollbrecht, J. Carlson, and H. Levkowetz, 'Extensible Authentication Protocol (EAP)', RFC-3748, June 2004.")
if mibBuilder.loadTexts:
    cdtPppEapPassword.setDescription("This object specifies the password used to construct an EAP response on a target PPP connection. This column is valid only if the 'eapPassword' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppIpcpAddrOption_Type(Integer32):
    """Custom type cdtPppIpcpAddrOption based on Integer32"""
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
        *(("other", 1),
          ("accept", 2),
          ("required", 3),
          ("unique", 4))
    )


_CdtPppIpcpAddrOption_Type.__name__ = "Integer32"
_CdtPppIpcpAddrOption_Object = MibTableColumn
cdtPppIpcpAddrOption = _CdtPppIpcpAddrOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 28),
    _CdtPppIpcpAddrOption_Type()
)
cdtPppIpcpAddrOption.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppIpcpAddrOption.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppIpcpAddrOption.setReference("G. McGregor, 'The PPP Internet Protocol Control Protocol (IPCP)', RFC-1332, May 1992.")
if mibBuilder.loadTexts:
    cdtPppIpcpAddrOption.setDescription("This object specifies the IPCP address option for a target PPP connection: 'other' The implementation of this MIB module does not recognize the configured IPCP address option. 'accept' The system accepts any non-zero IP address from the peer of a target PPP connection. 'required' The system disconnects the peer of a target PPP connection if it could not negotiate an IP address. 'unique' The system disconnects the peer of a target PPP connection if the IP address is already in use. This column is valid only if the 'ipcpAddrOption' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppIpcpDnsOption_Type(Integer32):
    """Custom type cdtPppIpcpDnsOption based on Integer32"""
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
        *(("other", 1),
          ("accept", 2),
          ("request", 3),
          ("reject", 4))
    )


_CdtPppIpcpDnsOption_Type.__name__ = "Integer32"
_CdtPppIpcpDnsOption_Object = MibTableColumn
cdtPppIpcpDnsOption = _CdtPppIpcpDnsOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 29),
    _CdtPppIpcpDnsOption_Type()
)
cdtPppIpcpDnsOption.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppIpcpDnsOption.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppIpcpDnsOption.setReference("G. McGregor, 'The PPP Internet Protocol Control Protocol (IPCP)', RFC-1332, May 1992.")
if mibBuilder.loadTexts:
    cdtPppIpcpDnsOption.setDescription("This object specifies the IPCP DNS option for the dynamic interface: 'other' The implementation of this MIB module does not recognize the configured DNS option. 'accept' The system accepts any non-zero DNS address form the peer of a target PPP connection. 'request' The system requests the DNS address from the peer of a target PPP connection. 'reject' The system rejects the DNS option from the peer of a target PPP connection. This column is valid only if the 'ipcpDnsOption' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppIpcpDnsPrimary_Type(InetAddressIPv4):
    """Custom type cdtPppIpcpDnsPrimary based on InetAddressIPv4"""
    defaultHexValue = "00000000"


_CdtPppIpcpDnsPrimary_Type.__name__ = "InetAddressIPv4"
_CdtPppIpcpDnsPrimary_Object = MibTableColumn
cdtPppIpcpDnsPrimary = _CdtPppIpcpDnsPrimary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 30),
    _CdtPppIpcpDnsPrimary_Type()
)
cdtPppIpcpDnsPrimary.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppIpcpDnsPrimary.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppIpcpDnsPrimary.setReference("G. McGregor, 'The PPP Internet Protocol Control Protocol (IPCP)', RFC-1332, May 1992.")
if mibBuilder.loadTexts:
    cdtPppIpcpDnsPrimary.setDescription("This object specifies the IP address of the primary DNS server offered to the peer of a target PPP connection. This column is valid only if the 'ipcpDnsPrimary' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppIpcpDnsSecondary_Type(InetAddressIPv4):
    """Custom type cdtPppIpcpDnsSecondary based on InetAddressIPv4"""
    defaultHexValue = "00000000"


_CdtPppIpcpDnsSecondary_Type.__name__ = "InetAddressIPv4"
_CdtPppIpcpDnsSecondary_Object = MibTableColumn
cdtPppIpcpDnsSecondary = _CdtPppIpcpDnsSecondary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 31),
    _CdtPppIpcpDnsSecondary_Type()
)
cdtPppIpcpDnsSecondary.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppIpcpDnsSecondary.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppIpcpDnsSecondary.setReference("G. McGregor, 'The PPP Internet Protocol Control Protocol (IPCP)', RFC-1332, May 1992.")
if mibBuilder.loadTexts:
    cdtPppIpcpDnsSecondary.setDescription("This object specifies the IP address of the secondary DNS server offered to the peer of a target PPP connection. This column is valid only if the 'ipcpDnsSecondary' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppIpcpWinsOption_Type(Integer32):
    """Custom type cdtPppIpcpWinsOption based on Integer32"""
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
        *(("other", 1),
          ("accept", 2),
          ("request", 3),
          ("reject", 4))
    )


_CdtPppIpcpWinsOption_Type.__name__ = "Integer32"
_CdtPppIpcpWinsOption_Object = MibTableColumn
cdtPppIpcpWinsOption = _CdtPppIpcpWinsOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 32),
    _CdtPppIpcpWinsOption_Type()
)
cdtPppIpcpWinsOption.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppIpcpWinsOption.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppIpcpWinsOption.setReference("G. McGregor, 'The PPP Internet Protocol Control Protocol (IPCP)', RFC-1332, May 1992.")
if mibBuilder.loadTexts:
    cdtPppIpcpWinsOption.setDescription("This object specifies the IPCP WINS option for a target PPP connection: 'other' The implementation of this MIB module does not recognize the configured WINS option. 'accept' The system accepts any non-zero WINS address from the peer of a target PPP connection. 'request' The system requests the WINS address from the peer of a target PPP connection. 'reject' The system rejects the WINS option from the peer of a target PPP connection. This column is valid only if the 'ipcpWinsOption' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppIpcpWinsPrimary_Type(InetAddressIPv4):
    """Custom type cdtPppIpcpWinsPrimary based on InetAddressIPv4"""
    defaultHexValue = "00000000"


_CdtPppIpcpWinsPrimary_Type.__name__ = "InetAddressIPv4"
_CdtPppIpcpWinsPrimary_Object = MibTableColumn
cdtPppIpcpWinsPrimary = _CdtPppIpcpWinsPrimary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 33),
    _CdtPppIpcpWinsPrimary_Type()
)
cdtPppIpcpWinsPrimary.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppIpcpWinsPrimary.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppIpcpWinsPrimary.setReference("G. McGregor, 'The PPP Internet Protocol Control Protocol (IPCP)', RFC-1332, May 1992.")
if mibBuilder.loadTexts:
    cdtPppIpcpWinsPrimary.setDescription("This object specifies the IP address of the primary WINS server offered to the peer of a target PPP connection. This column is valid only if the 'ipcpWinsPrimary' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppIpcpWinsSecondary_Type(InetAddressIPv4):
    """Custom type cdtPppIpcpWinsSecondary based on InetAddressIPv4"""
    defaultHexValue = "00000000"


_CdtPppIpcpWinsSecondary_Type.__name__ = "InetAddressIPv4"
_CdtPppIpcpWinsSecondary_Object = MibTableColumn
cdtPppIpcpWinsSecondary = _CdtPppIpcpWinsSecondary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 34),
    _CdtPppIpcpWinsSecondary_Type()
)
cdtPppIpcpWinsSecondary.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppIpcpWinsSecondary.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppIpcpWinsSecondary.setReference("G. McGregor, 'The PPP Internet Protocol Control Protocol (IPCP)', RFC-1332, May 1992.")
if mibBuilder.loadTexts:
    cdtPppIpcpWinsSecondary.setDescription("This object specifies the IP address of the secondary WINS server offered to the peer of a target PPP connection. This column is valid only if the 'ipcpWinsSecondary' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppIpcpMaskOption_Type(Integer32):
    """Custom type cdtPppIpcpMaskOption based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("request", 2),
          ("reject", 3))
    )


_CdtPppIpcpMaskOption_Type.__name__ = "Integer32"
_CdtPppIpcpMaskOption_Object = MibTableColumn
cdtPppIpcpMaskOption = _CdtPppIpcpMaskOption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 35),
    _CdtPppIpcpMaskOption_Type()
)
cdtPppIpcpMaskOption.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppIpcpMaskOption.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppIpcpMaskOption.setReference("G. McGregor, 'The PPP Internet Protocol Control Protocol (IPCP)', RFC-1332, May 1992.")
if mibBuilder.loadTexts:
    cdtPppIpcpMaskOption.setDescription("This object specifies the IPCP IP subnet mask option for a target PPP connection: 'other' The implementation of this MIB module does not recognize the configured IP subnet mask option. 'request' The system requests the IP subnet mask from the peer of a target PPP connection. 'reject' The system rejects the IP subnet mask option from the peer of a target PPP connection. This column is valid only if the 'ipcpMaskOption' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppIpcpMask_Type(InetAddressIPv4):
    """Custom type cdtPppIpcpMask based on InetAddressIPv4"""
    defaultHexValue = "00000000"


_CdtPppIpcpMask_Type.__name__ = "InetAddressIPv4"
_CdtPppIpcpMask_Object = MibTableColumn
cdtPppIpcpMask = _CdtPppIpcpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 36),
    _CdtPppIpcpMask_Type()
)
cdtPppIpcpMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppIpcpMask.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppIpcpMask.setReference("G. McGregor, 'The PPP Internet Protocol Control Protocol (IPCP)', RFC-1332, May 1992.")
if mibBuilder.loadTexts:
    cdtPppIpcpMask.setDescription("This object specifies the IP address mask offered to the peer of a target PPP connection. This column is valid only if the 'ipcpMask' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppPeerDefIpAddrOpts_Type(Bits):
    """Custom type cdtPppPeerDefIpAddrOpts based on Bits"""
    defaultBinValue = "1"

    namedValues = NamedValues(
        *(("ipAddrForced", 0),
          ("matchAaaPools", 1),
          ("staticPool", 2))
    )

_CdtPppPeerDefIpAddrOpts_Type.__name__ = "Bits"
_CdtPppPeerDefIpAddrOpts_Object = MibTableColumn
cdtPppPeerDefIpAddrOpts = _CdtPppPeerDefIpAddrOpts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 37),
    _CdtPppPeerDefIpAddrOpts_Type()
)
cdtPppPeerDefIpAddrOpts.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppPeerDefIpAddrOpts.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPeerDefIpAddrOpts.setDescription("This object specifies options that affect how the system assigns an IP address to the peer of a target PPP connection: 'ipAddrForced' This option forces the system to assign the next available IP address in the pool to the peer of a target PPP connection. When disabled, the peer may negotiate a specific IP address or the system can assign the peer its previously assigned IP address. 'matchAaaPools' This option specifies that the names of the IP address pools provided by an external AAA server must appear in the corresponding list of IP address pool specified by the cdtPppPeerIpAddrPoolTable. 'backupPools' This option specifies that the corresponding names of the IP address pools specified by the cditPppPeerIpAddrPoolTable serve as backup pools to those provided by an external AAA server. 'staticPools' This option suppresses an attempt to load pools from an external AAA server when the system encounters a missing pool name. This column is valid only if the 'peerIpAddrOpts' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppPeerDefIpAddrSrc_Type(Integer32):
    """Custom type cdtPppPeerDefIpAddrSrc based on Integer32"""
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
        *(("static", 1),
          ("pool", 2),
          ("dhcp", 3))
    )


_CdtPppPeerDefIpAddrSrc_Type.__name__ = "Integer32"
_CdtPppPeerDefIpAddrSrc_Object = MibTableColumn
cdtPppPeerDefIpAddrSrc = _CdtPppPeerDefIpAddrSrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 38),
    _CdtPppPeerDefIpAddrSrc_Type()
)
cdtPppPeerDefIpAddrSrc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppPeerDefIpAddrSrc.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPeerDefIpAddrSrc.setDescription("This object specifies how the system assigns an IP address to the peer of a target PPP connection: 'static' The system assigns the IP address specified by the corresponding instance of cdtPppPeerDefIpAddr. 'pool' The system allocates the first available IP address from the corresponding list of named pools contained by the cdtPppPeerIpAddrPoolTable. 'dhcp' The system acts as a DHCP proxy-client to obtain an IP address. This column is valid only if the 'peerDefIpAddrSrc' bit of the corresponding instance of cdtPppValid is '1'.")


class _CdtPppPeerDefIpAddr_Type(InetAddressIPv4):
    """Custom type cdtPppPeerDefIpAddr based on InetAddressIPv4"""
    defaultHexValue = "00000000"


_CdtPppPeerDefIpAddr_Type.__name__ = "InetAddressIPv4"
_CdtPppPeerDefIpAddr_Object = MibTableColumn
cdtPppPeerDefIpAddr = _CdtPppPeerDefIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 1, 1, 39),
    _CdtPppPeerDefIpAddr_Type()
)
cdtPppPeerDefIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppPeerDefIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPeerDefIpAddr.setDescription("This object specifies the IP address the system assigns to the peer of a target PPP connection. This column is valid only if the 'peerDefIpAddr' bit of the corresponding instance of cdtPppValid is '1'.")
_CdtPppPeerIpAddrPoolTable_Object = MibTable
cdtPppPeerIpAddrPoolTable = _CdtPppPeerIpAddrPoolTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolTable.setDescription("This table contains a prioritized list of named pools for each PPP template. A list corresponding to a PPP template specifies the pools the system searches in an attempt to assign an IP address to the peer of a target PPP connection. The system searches the pools in the order of their priority. This table has an expansion dependent relationship on the cdtPppTemplateTable, containing zero or more rows for each PPP template.")
_CdtPppPeerIpAddrPoolEntry_Object = MibTableRow
cdtPppPeerIpAddrPoolEntry = _CdtPppPeerIpAddrPoolEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 2, 1)
)
cdtPppPeerIpAddrPoolEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateName"),
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPeerIpAddrPoolPriority"),
)
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolEntry.setDescription("An entry specifies a named pool in a list of pools associated with a PPP template. A PPP template can only have named pools associated with it if it has a cdtPppPeerIpAddrSrc of 'pool'. Any attempt to create an entry for a PPP template that does not have a cdtPppPeerIpAddrSrc of 'pool' must result in a response having an error-status of 'inconsistentValue'. The system automatically creates a corresponding entry when the system associates a named pool with a PPP template through another management entity (e.g., the system's local console). The system automatically destroys an entry under the following circumstances: 1) The system or EMS/NMS destroys the corresponding row in the cdtTemplateTable. 2) The system or EMS/NMS sets the corresponding instance of cdtPppPeerIpAddrSrc with a value other than 'pool'.")


class _CdtPppPeerIpAddrPoolPriority_Type(Unsigned32):
    """Custom type cdtPppPeerIpAddrPoolPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdtPppPeerIpAddrPoolPriority_Type.__name__ = "Unsigned32"
_CdtPppPeerIpAddrPoolPriority_Object = MibTableColumn
cdtPppPeerIpAddrPoolPriority = _CdtPppPeerIpAddrPoolPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 2, 1, 1),
    _CdtPppPeerIpAddrPoolPriority_Type()
)
cdtPppPeerIpAddrPoolPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolPriority.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolPriority.setDescription("This object indicates the relative priority of the named pool in the list corresponding to a PPP template. The system searches pools in the order of priority, where lower values represent higher priority.")
_CdtPppPeerIpAddrPoolStatus_Type = RowStatus
_CdtPppPeerIpAddrPoolStatus_Object = MibTableColumn
cdtPppPeerIpAddrPoolStatus = _CdtPppPeerIpAddrPoolStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 2, 1, 2),
    _CdtPppPeerIpAddrPoolStatus_Type()
)
cdtPppPeerIpAddrPoolStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolStatus.setDescription("This object specifies the status of the entry. The following columns must be valid before activating a subscriber access profile: - cdtPppPeerIpAddrPoolStorage - cdtPppPeerIpAddrPoolName However, these objects specify a default value. Thus, it is possible to use create-and-go semantics without setting any additional columns. An implementation must not allow the EMS/NMS to create an entry if the corresponding instance of cdtPppPeerIpAddrSrc is not 'pool'. An implementation must allow the EMS/NMS to modify any column when this column is 'active'.")


class _CdtPppPeerIpAddrPoolStorage_Type(StorageType):
    """Custom type cdtPppPeerIpAddrPoolStorage based on StorageType"""
    defaultValue = 2


_CdtPppPeerIpAddrPoolStorage_Type.__name__ = "StorageType"
_CdtPppPeerIpAddrPoolStorage_Object = MibTableColumn
cdtPppPeerIpAddrPoolStorage = _CdtPppPeerIpAddrPoolStorage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 2, 1, 3),
    _CdtPppPeerIpAddrPoolStorage_Type()
)
cdtPppPeerIpAddrPoolStorage.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolStorage.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolStorage.setDescription("This object specifies what happens to the name pool entry upon restart. If the corresponding instance of cdtTemplateSrc is not 'local', then this column must be 'volatile'.")


class _CdtPppPeerIpAddrPoolName_Type(SnmpAdminString):
    """Custom type cdtPppPeerIpAddrPoolName based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtPppPeerIpAddrPoolName_Type.__name__ = "SnmpAdminString"
_CdtPppPeerIpAddrPoolName_Object = MibTableColumn
cdtPppPeerIpAddrPoolName = _CdtPppPeerIpAddrPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 3, 2, 1, 4),
    _CdtPppPeerIpAddrPoolName_Type()
)
cdtPppPeerIpAddrPoolName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppPeerIpAddrPoolName.setDescription("This object specifies the name of the IP address pool associated with the PPP template.")
_CdtEthernet_ObjectIdentity = ObjectIdentity
cdtEthernet = _CdtEthernet_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 4)
)
_CdtEthernetTemplateTable_Object = MibTable
cdtEthernetTemplateTable = _CdtEthernetTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cdtEthernetTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtEthernetTemplateTable.setDescription("This table contains attributes relating to dynamic interfaces initiated on Ethernet virtual interfaces (e.g., EoMPLS) or automatically created VLANs. This table has a sparse-dependent relationship on the cdtTemplateTable, containing a row for each dynamic template having a cdtTemplateType of one of the following values: 'derived' 'ethernet'")
_CdtEthernetTemplateEntry_Object = MibTableRow
cdtEthernetTemplateEntry = _CdtEthernetTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 4, 1, 1)
)
cdtEthernetTemplateEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateName"),
)
if mibBuilder.loadTexts:
    cdtEthernetTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtEthernetTemplateEntry.setDescription("An entry containing attributes relating to dynamic interfaces initiated on Ethernet virtual interfaces (e.g., EoMPLS) or automatically created VLANs. The system automatically creates an entry when the system or the EMS/NMS creates a row in the cdtTemplateTable with a cdtTemplateType of one of the following values: 'derived' 'ethernet' Likewise, the system automatically destroys an entry when the system or the EMS/NMS destroys the corresponding row in the cdtTemplateTable.")


class _CdtEthernetValid_Type(Bits):
    """Custom type cdtEthernetValid based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("bridgeDomain", 0),
          ("pppoeEnable", 1),
          ("ipv4PointToPoint", 2),
          ("macAddr", 3))
    )

_CdtEthernetValid_Type.__name__ = "Bits"
_CdtEthernetValid_Object = MibTableColumn
cdtEthernetValid = _CdtEthernetValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 4, 1, 1, 1),
    _CdtEthernetValid_Type()
)
cdtEthernetValid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtEthernetValid.setStatus("current")
if mibBuilder.loadTexts:
    cdtEthernetValid.setDescription("This object specifies which attributes in the dynamic template have been configured to valid values. Each bit in this bit string corresponds to a column in this table. If the bit is '0', then the value of the corresponding column is not valid. If the bit is '1', then the value of the corresponding column has been configured to a valid value. The following list specifies the mappings between bits and the columns: bridgeDomain => cdtEthernetBridgeDomain pppoeEnable => cdtEthernetPppoeEnable ipv4PointToPoint => cdtEthernetIpv4PointToPoint macAddr => cdtEthernetMacAddr")


class _CdtEthernetBridgeDomain_Type(SnmpAdminString):
    """Custom type cdtEthernetBridgeDomain based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtEthernetBridgeDomain_Type.__name__ = "SnmpAdminString"
_CdtEthernetBridgeDomain_Object = MibTableColumn
cdtEthernetBridgeDomain = _CdtEthernetBridgeDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 4, 1, 1, 2),
    _CdtEthernetBridgeDomain_Type()
)
cdtEthernetBridgeDomain.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtEthernetBridgeDomain.setStatus("current")
if mibBuilder.loadTexts:
    cdtEthernetBridgeDomain.setDescription("This object specifies the name of the bridge domain...")


class _CdtEthernetPppoeEnable_Type(TruthValue):
    """Custom type cdtEthernetPppoeEnable based on TruthValue"""
    defaultValue = 2


_CdtEthernetPppoeEnable_Type.__name__ = "TruthValue"
_CdtEthernetPppoeEnable_Object = MibTableColumn
cdtEthernetPppoeEnable = _CdtEthernetPppoeEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 4, 1, 1, 3),
    _CdtEthernetPppoeEnable_Type()
)
cdtEthernetPppoeEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtEthernetPppoeEnable.setStatus("current")
if mibBuilder.loadTexts:
    cdtEthernetPppoeEnable.setDescription("This object specifies whether...")


class _CdtEthernetIpv4PointToPoint_Type(TruthValue):
    """Custom type cdtEthernetIpv4PointToPoint based on TruthValue"""
    defaultValue = 2


_CdtEthernetIpv4PointToPoint_Type.__name__ = "TruthValue"
_CdtEthernetIpv4PointToPoint_Object = MibTableColumn
cdtEthernetIpv4PointToPoint = _CdtEthernetIpv4PointToPoint_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 4, 1, 1, 4),
    _CdtEthernetIpv4PointToPoint_Type()
)
cdtEthernetIpv4PointToPoint.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtEthernetIpv4PointToPoint.setStatus("current")
if mibBuilder.loadTexts:
    cdtEthernetIpv4PointToPoint.setDescription("This object specifies whether...")


class _CdtEthernetMacAddr_Type(MacAddress):
    """Custom type cdtEthernetMacAddr based on MacAddress"""
    defaultHexValue = "000000000000"


_CdtEthernetMacAddr_Type.__name__ = "MacAddress"
_CdtEthernetMacAddr_Object = MibTableColumn
cdtEthernetMacAddr = _CdtEthernetMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 4, 1, 1, 5),
    _CdtEthernetMacAddr_Type()
)
cdtEthernetMacAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtEthernetMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cdtEthernetMacAddr.setDescription("This object specifies the...")
_CdtIpSubscriber_ObjectIdentity = ObjectIdentity
cdtIpSubscriber = _CdtIpSubscriber_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 5)
)
_CdtService_ObjectIdentity = ObjectIdentity
cdtService = _CdtService_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 6)
)
_CdtSrvTemplateTable_Object = MibTable
cdtSrvTemplateTable = _CdtSrvTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cdtSrvTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    cdtSrvTemplateTable.setDescription("This table contains attributes relating to a service. This table has a sparse-dependent relationship on the cdtTemplateTable, containing a row for each dynamic template having a cdtTemplateType of one of the following values: 'derived' 'service'")
_CdtSrvTemplateEntry_Object = MibTableRow
cdtSrvTemplateEntry = _CdtSrvTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 6, 1, 1)
)
cdtSrvTemplateEntry.setIndexNames(
    (0, "CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateName"),
)
if mibBuilder.loadTexts:
    cdtSrvTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdtSrvTemplateEntry.setDescription("An entry containing attributes relating to a service. The system automatically creates entry when the system or the EMS/NMS creates a row in the cdtTemplateTable with a cdtTemplateType of one of the following values: 'derived' 'service' Likewise, the system automatically destroys an entry when the system or the EMS/NMS destroys the corresponding row in the cdtTemplateTable.")


class _CdtSrvValid_Type(Bits):
    """Custom type cdtSrvValid based on Bits"""
    defaultBinValue = "0"

    namedValues = NamedValues(
        *(("networkSrv", 0),
          ("vpdnGroup", 1),
          ("sgSrvGroup", 2),
          ("sgSrvType", 3),
          ("multicast", 4))
    )

_CdtSrvValid_Type.__name__ = "Bits"
_CdtSrvValid_Object = MibTableColumn
cdtSrvValid = _CdtSrvValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 6, 1, 1, 1),
    _CdtSrvValid_Type()
)
cdtSrvValid.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtSrvValid.setStatus("current")
if mibBuilder.loadTexts:
    cdtSrvValid.setDescription("This object specifies which attributes in the dynamic template have been configured to valid values. Each bit in this bit string corresponds to a column in this table. If the bit is '0', then the value of the corresponding column is not valid. If the bit is '1', then the value of the corresponding column has been configured to a valid value. The following list specifies the mappings between bits and the columns: networkSrv => cdtSrvNetworkSrv vpdnGroup => cdtSrvVpdnGroup sgSrvGroup => cdtSrvGroup sgSrvType => cdtSrvSgSrvType multicast => cdtSrvMulticast")


class _CdtSrvNetworkSrv_Type(Integer32):
    """Custom type cdtSrvNetworkSrv based on Integer32"""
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
          ("none", 2),
          ("local", 3),
          ("vpdn", 4))
    )


_CdtSrvNetworkSrv_Type.__name__ = "Integer32"
_CdtSrvNetworkSrv_Object = MibTableColumn
cdtSrvNetworkSrv = _CdtSrvNetworkSrv_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 6, 1, 1, 2),
    _CdtSrvNetworkSrv_Type()
)
cdtSrvNetworkSrv.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtSrvNetworkSrv.setStatus("current")
if mibBuilder.loadTexts:
    cdtSrvNetworkSrv.setDescription("This object specifies the type of network service provided by the target service: 'other' The implementation of this MIB module does not recognize the configured network service. 'none' The target subscriber service does not provide a network service to subscribers sessions. 'local' The target subscriber service provides local termination for subscriber sessions. 'vpdn' The target subscriber service provides a Virtual Private Dialup Network service for subscriber sessions. This column is valid only if the 'networkSrv' bit of the corresponding instance of cdtSrvValid is '1'.")


class _CdtSrvVpdnGroup_Type(SnmpAdminString):
    """Custom type cdtSrvVpdnGroup based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtSrvVpdnGroup_Type.__name__ = "SnmpAdminString"
_CdtSrvVpdnGroup_Object = MibTableColumn
cdtSrvVpdnGroup = _CdtSrvVpdnGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 6, 1, 1, 3),
    _CdtSrvVpdnGroup_Type()
)
cdtSrvVpdnGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtSrvVpdnGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtSrvVpdnGroup.setDescription("This object specifies the name of the VPDN group used to configure the network service. This column is valid only if the 'vpdnGroup' bit of the corresponding instance of cdtSrvValid is '1'.")


class _CdtSrvSgSrvGroup_Type(SnmpAdminString):
    """Custom type cdtSrvSgSrvGroup based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CdtSrvSgSrvGroup_Type.__name__ = "SnmpAdminString"
_CdtSrvSgSrvGroup_Object = MibTableColumn
cdtSrvSgSrvGroup = _CdtSrvSgSrvGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 6, 1, 1, 4),
    _CdtSrvSgSrvGroup_Type()
)
cdtSrvSgSrvGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtSrvSgSrvGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtSrvSgSrvGroup.setDescription("This object specifies the name of the service group with which the system associates subscriber sessions. A service group specifies a set of services that may be active simultaneously for a given subscriber session. Typically, a service group contains a primary service and one or more secondary services. This column is valid only if the 'sgSrvGroup' bit of the corresponding instance of cdtSrvValid is '1'.")


class _CdtSrvSgSrvType_Type(Integer32):
    """Custom type cdtSrvSgSrvType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("primary", 1),
          ("secondary", 2))
    )


_CdtSrvSgSrvType_Type.__name__ = "Integer32"
_CdtSrvSgSrvType_Object = MibTableColumn
cdtSrvSgSrvType = _CdtSrvSgSrvType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 6, 1, 1, 5),
    _CdtSrvSgSrvType_Type()
)
cdtSrvSgSrvType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtSrvSgSrvType.setStatus("current")
if mibBuilder.loadTexts:
    cdtSrvSgSrvType.setDescription("This object specifies whether the target service specifies a network-forwarding policy: 'primary' The target service specifies a network-forwarding policy. Primary services are mutually exclusive; that is, only one primary service can be activated for any given subscriber session. 'secondary' The target service has a dependence on the primary service in the group specified by the corresponding instance of cdtSuBSrvSgSrvGroup. After the system activates the primary service, it activates secondary services. When the system deactivates the primary service, then it deactivates all the secondary services in the service group. This column is valid only if the 'sgSrvType' bit of the corresponding instance of cdtSrvValid is '1'.")


class _CdtSrvMulticast_Type(TruthValue):
    """Custom type cdtSrvMulticast based on TruthValue"""
    defaultValue = 2


_CdtSrvMulticast_Type.__name__ = "TruthValue"
_CdtSrvMulticast_Object = MibTableColumn
cdtSrvMulticast = _CdtSrvMulticast_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 6, 1, 1, 6),
    _CdtSrvMulticast_Type()
)
cdtSrvMulticast.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdtSrvMulticast.setStatus("current")
if mibBuilder.loadTexts:
    cdtSrvMulticast.setDescription("This objects specifies whether the system enables multicast service for subscriber sessions of the target service. This column is valid only if the 'sgSrvMcastRoutingIf' bit of the corresponding instance of cdtSrvValid is '1'.")
_CdtSubscriberGroup_ObjectIdentity = ObjectIdentity
cdtSubscriberGroup = _CdtSubscriberGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 1, 7)
)
_CiscoDynamicTemplateMIBConform_ObjectIdentity = ObjectIdentity
ciscoDynamicTemplateMIBConform = _CiscoDynamicTemplateMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2)
)
_CiscoDynamicTemplateMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDynamicTemplateMIBCompliances = _CiscoDynamicTemplateMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2, 1)
)
_CiscoDynamicTemplateMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDynamicTemplateMIBGroups = _CiscoDynamicTemplateMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2, 2)
)

# Managed Objects groups

cdtBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2, 2, 1)
)
cdtBaseGroup.setObjects(
      *(("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateStatus"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateStorage"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateType"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateSrc"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateUsageCount"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateTargetStatus"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateTargetStorage"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateAssociationPrecedence"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateUsageTargetType"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtTemplateUsageTargetId"))
)
if mibBuilder.loadTexts:
    cdtBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtBaseGroup.setDescription("This group contains objects describing dynamic templates, targets of dynamic templates, and the associations between dynamic templates and targets.")

cdtCommonGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2, 2, 2)
)
cdtCommonGroup.setObjects(
      *(("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonValid"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonDescr"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonKeepaliveInt"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonKeepaliveRetries"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonVrf"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonAddrPool"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonIpv4AccessGroup"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonIpv4Unreachables"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonIpv6AccessGroup"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonIpv6Unreachables"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonSrvSubControl"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonSrvRedirect"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonSrvAcct"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonSrvQos"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonSrvNetflow"))
)
if mibBuilder.loadTexts:
    cdtCommonGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtCommonGroup.setDescription("This group contains objects describing attributes common to all dynamic templates.")

cdtIfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2, 2, 3)
)
cdtIfGroup.setObjects(
      *(("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfValid"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfMtu"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfCdpEnable"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfFlowMonitor"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv4Unnumbered"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv4SubEnable"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv4Mtu"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv4TcpMssAdjust"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv4VerifyUniRpf"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv4VerifyUniRpfAcl"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv4VerifyUniRpfOpts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6Enable"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6SubEnable"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6TcpMssAdjust"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6VerifyUniRpf"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6VerifyUniRpfAcl"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6VerifyUniRpfOpts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdPrefix"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdPrefixLength"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdValidLife"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdPreferredLife"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdOpts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdDadAttempts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdNsInterval"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdReachableTime"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdRaIntervalUnits"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdRaIntervalMax"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdRaIntervalMin"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdRaLife"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfIpv6NdRouterPreference"))
)
if mibBuilder.loadTexts:
    cdtIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtIfGroup.setDescription("This group contains objects describing attributes common to dynamic templates applied to dynamic interfaces.")

cdtPppGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2, 2, 4)
)
cdtPppGroup.setObjects(
      *(("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppValid"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppAccounting"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppAuthentication"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppAuthenticationMethods"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppAuthorization"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppLoopbackIgnore"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMaxBadAuth"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMaxConfigure"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMaxFailure"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMaxTerminate"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppTimeoutAuthentication"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppTimeoutRetry"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppChapOpts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppChapHostname"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppChapPassword"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMsChapV1Opts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMsChapV1Hostname"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMsChapV1Password"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMsChapV2Opts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMsChapV2Hostname"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppMsChapV2Password"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPapOpts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPapUsername"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPapPassword"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppEapOpts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppEapIdentity"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppEapPassword"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppIpcpAddrOption"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppIpcpDnsOption"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppIpcpDnsPrimary"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppIpcpDnsSecondary"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppIpcpWinsOption"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppIpcpWinsPrimary"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppIpcpWinsSecondary"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppIpcpMaskOption"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppIpcpMask"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPeerDefIpAddrOpts"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPeerDefIpAddrSrc"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPeerDefIpAddr"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPeerIpAddrPoolStatus"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPeerIpAddrPoolStorage"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppPeerIpAddrPoolName"))
)
if mibBuilder.loadTexts:
    cdtPppGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtPppGroup.setDescription("This group contains objects describing attributes contained by PPP templates.")

cdtEthernetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2, 2, 5)
)
cdtEthernetGroup.setObjects(
      *(("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtEthernetValid"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtEthernetBridgeDomain"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtEthernetPppoeEnable"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtEthernetIpv4PointToPoint"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtEthernetMacAddr"))
)
if mibBuilder.loadTexts:
    cdtEthernetGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtEthernetGroup.setDescription("This group contains objects describing attributes contained by Ethernet templates.")

cdtSrvGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2, 2, 6)
)
cdtSrvGroup.setObjects(
      *(("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtSrvValid"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtSrvNetworkSrv"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtSrvVpdnGroup"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtSrvSgSrvGroup"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtSrvSgSrvType"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtSrvMulticast"))
)
if mibBuilder.loadTexts:
    cdtSrvGroup.setStatus("current")
if mibBuilder.loadTexts:
    cdtSrvGroup.setDescription("This group contains objects describing attributes contained by service templates.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDynamicTemplateR1Compliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 784, 2, 1, 1)
)
ciscoDynamicTemplateR1Compliance.setObjects(
      *(("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtBaseGroup"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtCommonGroup"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtIfGroup"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtPppGroup"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtEthernetGroup"),
        ("CISCO-DYNAMIC-TEMPLATE-MIB", "cdtSrvGroup"))
)
if mibBuilder.loadTexts:
    ciscoDynamicTemplateR1Compliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDynamicTemplateR1Compliance.setDescription("This compliance statement specifies the minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-DYNAMIC-TEMPLATE-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DYNAMIC-TEMPLATE-MIB",
    **{"ciscoDynamicTemplateMIB": ciscoDynamicTemplateMIB,
       "ciscoDynamicTemplateMIBNotifs": ciscoDynamicTemplateMIBNotifs,
       "ciscoDynamicTemplateMIBObjects": ciscoDynamicTemplateMIBObjects,
       "cdtBase": cdtBase,
       "cdtTemplateTable": cdtTemplateTable,
       "cdtTemplateEntry": cdtTemplateEntry,
       "cdtTemplateName": cdtTemplateName,
       "cdtTemplateStatus": cdtTemplateStatus,
       "cdtTemplateStorage": cdtTemplateStorage,
       "cdtTemplateType": cdtTemplateType,
       "cdtTemplateSrc": cdtTemplateSrc,
       "cdtTemplateUsageCount": cdtTemplateUsageCount,
       "cdtTemplateTargetTable": cdtTemplateTargetTable,
       "cdtTemplateTargetEntry": cdtTemplateTargetEntry,
       "cdtTemplateTargetType": cdtTemplateTargetType,
       "cdtTemplateTargetId": cdtTemplateTargetId,
       "cdtTemplateTargetStatus": cdtTemplateTargetStatus,
       "cdtTemplateTargetStorage": cdtTemplateTargetStorage,
       "cdtTemplateAssociationTable": cdtTemplateAssociationTable,
       "cdtTemplateAssociationEntry": cdtTemplateAssociationEntry,
       "cdtTemplateAssociationName": cdtTemplateAssociationName,
       "cdtTemplateAssociationPrecedence": cdtTemplateAssociationPrecedence,
       "cdtTemplateUsageTable": cdtTemplateUsageTable,
       "cdtTemplateUsageEntry": cdtTemplateUsageEntry,
       "cdtTemplateUsageTargetType": cdtTemplateUsageTargetType,
       "cdtTemplateUsageTargetId": cdtTemplateUsageTargetId,
       "cdtTemplateCommonTable": cdtTemplateCommonTable,
       "cdtTemplateCommonEntry": cdtTemplateCommonEntry,
       "cdtCommonValid": cdtCommonValid,
       "cdtCommonDescr": cdtCommonDescr,
       "cdtCommonKeepaliveInt": cdtCommonKeepaliveInt,
       "cdtCommonKeepaliveRetries": cdtCommonKeepaliveRetries,
       "cdtCommonVrf": cdtCommonVrf,
       "cdtCommonAddrPool": cdtCommonAddrPool,
       "cdtCommonIpv4AccessGroup": cdtCommonIpv4AccessGroup,
       "cdtCommonIpv4Unreachables": cdtCommonIpv4Unreachables,
       "cdtCommonIpv6AccessGroup": cdtCommonIpv6AccessGroup,
       "cdtCommonIpv6Unreachables": cdtCommonIpv6Unreachables,
       "cdtCommonSrvSubControl": cdtCommonSrvSubControl,
       "cdtCommonSrvRedirect": cdtCommonSrvRedirect,
       "cdtCommonSrvAcct": cdtCommonSrvAcct,
       "cdtCommonSrvQos": cdtCommonSrvQos,
       "cdtCommonSrvNetflow": cdtCommonSrvNetflow,
       "cdtCommonIf": cdtCommonIf,
       "cdtIfTemplateTable": cdtIfTemplateTable,
       "cdtIfTemplateEntry": cdtIfTemplateEntry,
       "cdtIfValid": cdtIfValid,
       "cdtIfMtu": cdtIfMtu,
       "cdtIfCdpEnable": cdtIfCdpEnable,
       "cdtIfFlowMonitor": cdtIfFlowMonitor,
       "cdtIfIpv4Unnumbered": cdtIfIpv4Unnumbered,
       "cdtIfIpv4SubEnable": cdtIfIpv4SubEnable,
       "cdtIfIpv4Mtu": cdtIfIpv4Mtu,
       "cdtIfIpv4TcpMssAdjust": cdtIfIpv4TcpMssAdjust,
       "cdtIfIpv4VerifyUniRpf": cdtIfIpv4VerifyUniRpf,
       "cdtIfIpv4VerifyUniRpfAcl": cdtIfIpv4VerifyUniRpfAcl,
       "cdtIfIpv4VerifyUniRpfOpts": cdtIfIpv4VerifyUniRpfOpts,
       "cdtIfIpv6Enable": cdtIfIpv6Enable,
       "cdtIfIpv6SubEnable": cdtIfIpv6SubEnable,
       "cdtIfIpv6TcpMssAdjust": cdtIfIpv6TcpMssAdjust,
       "cdtIfIpv6VerifyUniRpf": cdtIfIpv6VerifyUniRpf,
       "cdtIfIpv6VerifyUniRpfAcl": cdtIfIpv6VerifyUniRpfAcl,
       "cdtIfIpv6VerifyUniRpfOpts": cdtIfIpv6VerifyUniRpfOpts,
       "cdtIfIpv6NdPrefix": cdtIfIpv6NdPrefix,
       "cdtIfIpv6NdPrefixLength": cdtIfIpv6NdPrefixLength,
       "cdtIfIpv6NdValidLife": cdtIfIpv6NdValidLife,
       "cdtIfIpv6NdPreferredLife": cdtIfIpv6NdPreferredLife,
       "cdtIfIpv6NdOpts": cdtIfIpv6NdOpts,
       "cdtIfIpv6NdDadAttempts": cdtIfIpv6NdDadAttempts,
       "cdtIfIpv6NdNsInterval": cdtIfIpv6NdNsInterval,
       "cdtIfIpv6NdReachableTime": cdtIfIpv6NdReachableTime,
       "cdtIfIpv6NdRaIntervalUnits": cdtIfIpv6NdRaIntervalUnits,
       "cdtIfIpv6NdRaIntervalMax": cdtIfIpv6NdRaIntervalMax,
       "cdtIfIpv6NdRaIntervalMin": cdtIfIpv6NdRaIntervalMin,
       "cdtIfIpv6NdRaLife": cdtIfIpv6NdRaLife,
       "cdtIfIpv6NdRouterPreference": cdtIfIpv6NdRouterPreference,
       "cdtPpp": cdtPpp,
       "cdtPppTemplateTable": cdtPppTemplateTable,
       "cdtPppTemplateEntry": cdtPppTemplateEntry,
       "cdtPppValid": cdtPppValid,
       "cdtPppAccounting": cdtPppAccounting,
       "cdtPppAuthentication": cdtPppAuthentication,
       "cdtPppAuthenticationMethods": cdtPppAuthenticationMethods,
       "cdtPppAuthorization": cdtPppAuthorization,
       "cdtPppLoopbackIgnore": cdtPppLoopbackIgnore,
       "cdtPppMaxBadAuth": cdtPppMaxBadAuth,
       "cdtPppMaxConfigure": cdtPppMaxConfigure,
       "cdtPppMaxFailure": cdtPppMaxFailure,
       "cdtPppMaxTerminate": cdtPppMaxTerminate,
       "cdtPppTimeoutAuthentication": cdtPppTimeoutAuthentication,
       "cdtPppTimeoutRetry": cdtPppTimeoutRetry,
       "cdtPppChapOpts": cdtPppChapOpts,
       "cdtPppChapHostname": cdtPppChapHostname,
       "cdtPppChapPassword": cdtPppChapPassword,
       "cdtPppMsChapV1Opts": cdtPppMsChapV1Opts,
       "cdtPppMsChapV1Hostname": cdtPppMsChapV1Hostname,
       "cdtPppMsChapV1Password": cdtPppMsChapV1Password,
       "cdtPppMsChapV2Opts": cdtPppMsChapV2Opts,
       "cdtPppMsChapV2Hostname": cdtPppMsChapV2Hostname,
       "cdtPppMsChapV2Password": cdtPppMsChapV2Password,
       "cdtPppPapOpts": cdtPppPapOpts,
       "cdtPppPapUsername": cdtPppPapUsername,
       "cdtPppPapPassword": cdtPppPapPassword,
       "cdtPppEapOpts": cdtPppEapOpts,
       "cdtPppEapIdentity": cdtPppEapIdentity,
       "cdtPppEapPassword": cdtPppEapPassword,
       "cdtPppIpcpAddrOption": cdtPppIpcpAddrOption,
       "cdtPppIpcpDnsOption": cdtPppIpcpDnsOption,
       "cdtPppIpcpDnsPrimary": cdtPppIpcpDnsPrimary,
       "cdtPppIpcpDnsSecondary": cdtPppIpcpDnsSecondary,
       "cdtPppIpcpWinsOption": cdtPppIpcpWinsOption,
       "cdtPppIpcpWinsPrimary": cdtPppIpcpWinsPrimary,
       "cdtPppIpcpWinsSecondary": cdtPppIpcpWinsSecondary,
       "cdtPppIpcpMaskOption": cdtPppIpcpMaskOption,
       "cdtPppIpcpMask": cdtPppIpcpMask,
       "cdtPppPeerDefIpAddrOpts": cdtPppPeerDefIpAddrOpts,
       "cdtPppPeerDefIpAddrSrc": cdtPppPeerDefIpAddrSrc,
       "cdtPppPeerDefIpAddr": cdtPppPeerDefIpAddr,
       "cdtPppPeerIpAddrPoolTable": cdtPppPeerIpAddrPoolTable,
       "cdtPppPeerIpAddrPoolEntry": cdtPppPeerIpAddrPoolEntry,
       "cdtPppPeerIpAddrPoolPriority": cdtPppPeerIpAddrPoolPriority,
       "cdtPppPeerIpAddrPoolStatus": cdtPppPeerIpAddrPoolStatus,
       "cdtPppPeerIpAddrPoolStorage": cdtPppPeerIpAddrPoolStorage,
       "cdtPppPeerIpAddrPoolName": cdtPppPeerIpAddrPoolName,
       "cdtEthernet": cdtEthernet,
       "cdtEthernetTemplateTable": cdtEthernetTemplateTable,
       "cdtEthernetTemplateEntry": cdtEthernetTemplateEntry,
       "cdtEthernetValid": cdtEthernetValid,
       "cdtEthernetBridgeDomain": cdtEthernetBridgeDomain,
       "cdtEthernetPppoeEnable": cdtEthernetPppoeEnable,
       "cdtEthernetIpv4PointToPoint": cdtEthernetIpv4PointToPoint,
       "cdtEthernetMacAddr": cdtEthernetMacAddr,
       "cdtIpSubscriber": cdtIpSubscriber,
       "cdtService": cdtService,
       "cdtSrvTemplateTable": cdtSrvTemplateTable,
       "cdtSrvTemplateEntry": cdtSrvTemplateEntry,
       "cdtSrvValid": cdtSrvValid,
       "cdtSrvNetworkSrv": cdtSrvNetworkSrv,
       "cdtSrvVpdnGroup": cdtSrvVpdnGroup,
       "cdtSrvSgSrvGroup": cdtSrvSgSrvGroup,
       "cdtSrvSgSrvType": cdtSrvSgSrvType,
       "cdtSrvMulticast": cdtSrvMulticast,
       "cdtSubscriberGroup": cdtSubscriberGroup,
       "ciscoDynamicTemplateMIBConform": ciscoDynamicTemplateMIBConform,
       "ciscoDynamicTemplateMIBCompliances": ciscoDynamicTemplateMIBCompliances,
       "ciscoDynamicTemplateR1Compliance": ciscoDynamicTemplateR1Compliance,
       "ciscoDynamicTemplateMIBGroups": ciscoDynamicTemplateMIBGroups,
       "cdtBaseGroup": cdtBaseGroup,
       "cdtCommonGroup": cdtCommonGroup,
       "cdtIfGroup": cdtIfGroup,
       "cdtPppGroup": cdtPppGroup,
       "cdtEthernetGroup": cdtEthernetGroup,
       "cdtSrvGroup": cdtSrvGroup}
)
