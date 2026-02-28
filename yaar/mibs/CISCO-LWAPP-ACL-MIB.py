# SNMP MIB module (CISCO-LWAPP-ACL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-ACL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:43:24 2026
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

(CiscoURLString,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString")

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

ciscoLwappAclMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 577)
)
if mibBuilder.loadTexts:
    ciscoLwappAclMIB.setRevisions(
        ("2017-04-24 00:00",
         "2010-03-04 00:00",
         "2006-08-29 00:00",
         "2006-07-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappAclMIB.setLastUpdated("201704240000Z")
if mibBuilder.loadTexts:
    ciscoLwappAclMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappAclMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-wnbu-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappAclMIB.setDescription("This MIB is intended to be implemented on all those devices operating as Central Controllers (CC) that terminate the Light Weight Access Point Protocol tunnel from Light-weight LWAPP Access Points. This MIB provides configuration and status information about the ACLs on the controller. Particularly this mib covers the CPU ACLs for the wireless controllers. Traffic to the controller CPU comes from the NPU (Network Processing Unit). Using CPU ACLs, the user can place restrictions on type of traffic reaching the CPU of the controller from the NPU. CPU ACLs introduce an ACL for the traffic to the CPU of controller. With this ACL the type of packets reaching the CPU can be controlled. The mode of operation is as follows. The administrator designates one ACL for the traffic to the CPU. The ACL kicks in for packets from the NPU to the CPU. Each ACL is an ordered set of rules. If a rule matches then action for that rule is applied to the packet. The decision to send or drop the packet is taken based on the action parameter of the ACL. There will be no ACL for the packets from the CPU to the NPU. GLOSSARY Access Control List ( ACL ) A list of rules used to restrict the traffic reaching an interface or the CPU. Each ACL is an ordered set of rules and actions. If a rule matches then the action for that rule is applied to the packet. Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides acess to the distribution services via the wireless medium for associated clients. CPU ACL ( CPU ACL ) The ACL applied to the CPU. This controls the type of traffic reaching the CPU of the controller. Network Processing Unit ( NPU ) This entity is responsible for forwarding traffic to the CPU. The only exceptions are data coming through the console port and the Service port i.e. these communicate directly with the CPU and not via the NPU. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communciation between the Access Points and the Central Controller. REFERENCE [1] Part 11 Wireless LAN Medium Access Control ( MAC ) and Physical Layer ( PHY ) Specifications.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappAclMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappAclMIBNotifs = _CiscoLwappAclMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 0)
)
_CiscoLwappAclMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappAclMIBObjects = _CiscoLwappAclMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1)
)
_CiscoLwappCpuAcl_ObjectIdentity = ObjectIdentity
ciscoLwappCpuAcl = _CiscoLwappCpuAcl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 1)
)
_ClaCpuAclTable_Object = MibTable
claCpuAclTable = _ClaCpuAclTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 1, 1)
)
if mibBuilder.loadTexts:
    claCpuAclTable.setStatus("current")
if mibBuilder.loadTexts:
    claCpuAclTable.setDescription("This table represents the CPU ACL related parameters of the controller.")
_ClaCpuAclEntry_Object = MibTableRow
claCpuAclEntry = _ClaCpuAclEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 1, 1, 1)
)
claCpuAclEntry.setIndexNames(
    (0, "CISCO-LWAPP-ACL-MIB", "claCpuAclIndex"),
)
if mibBuilder.loadTexts:
    claCpuAclEntry.setStatus("current")
if mibBuilder.loadTexts:
    claCpuAclEntry.setDescription("Each entry represents a conceptual row in this table. For each CPU ACL of the controller, there will be a row.")
_ClaCpuAclIndex_Type = Unsigned32
_ClaCpuAclIndex_Object = MibTableColumn
claCpuAclIndex = _ClaCpuAclIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 1, 1, 1, 1),
    _ClaCpuAclIndex_Type()
)
claCpuAclIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    claCpuAclIndex.setStatus("current")
if mibBuilder.loadTexts:
    claCpuAclIndex.setDescription("This object represents unique instance of a CPU ACL on the controller.")


class _ClaCpuAclName_Type(SnmpAdminString):
    """Custom type claCpuAclName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_ClaCpuAclName_Type.__name__ = "SnmpAdminString"
_ClaCpuAclName_Object = MibTableColumn
claCpuAclName = _ClaCpuAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 1, 1, 1, 2),
    _ClaCpuAclName_Type()
)
claCpuAclName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claCpuAclName.setStatus("current")
if mibBuilder.loadTexts:
    claCpuAclName.setDescription("This object specifies name of the ACL applied to the CPU. The access list to be applied should already exist on the controller. If it is required to remove the ACL for the CPU, this field should be set to an empty string.")


class _ClaCpuAclPacketApplicability_Type(Integer32):
    """Custom type claCpuAclPacketApplicability based on Integer32"""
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
        *(("none", 1),
          ("wired", 2),
          ("wireless", 3),
          ("both", 4))
    )


_ClaCpuAclPacketApplicability_Type.__name__ = "Integer32"
_ClaCpuAclPacketApplicability_Object = MibTableColumn
claCpuAclPacketApplicability = _ClaCpuAclPacketApplicability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 1, 1, 1, 3),
    _ClaCpuAclPacketApplicability_Type()
)
claCpuAclPacketApplicability.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claCpuAclPacketApplicability.setStatus("current")
if mibBuilder.loadTexts:
    claCpuAclPacketApplicability.setDescription("This object specifies whether CPU ACL applied for only wired packets, wireless packets or both. From release 7.0 onwards, wired and wireless is not supported. A value of none(1) indicates that, no ACL applied to CPU. A value of wired(2) indicates that, ACL applied to wired packets. A value of wireless(3) indicates that, ACL applied to wireless packets. A value of both(4) indicates that, the attribute claCpuAclName got set.")
_CiscoLwappControllerAcl_ObjectIdentity = ObjectIdentity
ciscoLwappControllerAcl = _CiscoLwappControllerAcl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2)
)
_ClaAclTable_Object = MibTable
claAclTable = _ClaAclTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 1)
)
if mibBuilder.loadTexts:
    claAclTable.setStatus("current")
if mibBuilder.loadTexts:
    claAclTable.setDescription("The table represents the ACLs (Access Control Lists) and counter status on the Switch.")
_ClaAclEntry_Object = MibTableRow
claAclEntry = _ClaAclEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 1, 1)
)
claAclEntry.setIndexNames(
    (0, "CISCO-LWAPP-ACL-MIB", "claAclName"),
)
if mibBuilder.loadTexts:
    claAclEntry.setStatus("current")
if mibBuilder.loadTexts:
    claAclEntry.setDescription("Each entry represents a conceptual row in this table. For each ACL on the controller, there will be a row. ")


class _ClaAclName_Type(OctetString):
    """Custom type claAclName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_ClaAclName_Type.__name__ = "OctetString"
_ClaAclName_Object = MibTableColumn
claAclName = _ClaAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 1, 1, 1),
    _ClaAclName_Type()
)
claAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    claAclName.setStatus("current")
if mibBuilder.loadTexts:
    claAclName.setDescription("This object represents name of the Access Control List.")


class _ClaAclCounterClear_Type(TruthValue):
    """Custom type claAclCounterClear based on TruthValue"""
    defaultValue = 2


_ClaAclCounterClear_Type.__name__ = "TruthValue"
_ClaAclCounterClear_Object = MibTableColumn
claAclCounterClear = _ClaAclCounterClear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 1, 1, 2),
    _ClaAclCounterClear_Type()
)
claAclCounterClear.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claAclCounterClear.setStatus("current")
if mibBuilder.loadTexts:
    claAclCounterClear.setDescription("This object specifies the counter clear value of a unique ACL name. A value of 'true' indicates that, ACL counter will be cleared. A value of 'false' indicates that, ACL counter will not be cleared.")
_ClaAclRuleTable_Object = MibTable
claAclRuleTable = _ClaAclRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 2)
)
if mibBuilder.loadTexts:
    claAclRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    claAclRuleTable.setDescription("This table represents the rules and number of hits under ACL on the switch.")
_ClaAclRuleEntry_Object = MibTableRow
claAclRuleEntry = _ClaAclRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 2, 1)
)
claAclRuleEntry.setIndexNames(
    (0, "CISCO-LWAPP-ACL-MIB", "claAclName"),
    (0, "CISCO-LWAPP-ACL-MIB", "claAclRuleIndex"),
)
if mibBuilder.loadTexts:
    claAclRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    claAclRuleEntry.setDescription("Each entry represents a conceptual row in this table. For each ACL rule of the controller, there will be a row.")


class _ClaAclRuleIndex_Type(Unsigned32):
    """Custom type claAclRuleIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_ClaAclRuleIndex_Type.__name__ = "Unsigned32"
_ClaAclRuleIndex_Object = MibTableColumn
claAclRuleIndex = _ClaAclRuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 2, 1, 2),
    _ClaAclRuleIndex_Type()
)
claAclRuleIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    claAclRuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    claAclRuleIndex.setDescription("This object represents index of the ACL rule. This can be updated to reset the sequence of the rules of an ACL.")
_ClaAclRuleHits_Type = Counter32
_ClaAclRuleHits_Object = MibTableColumn
claAclRuleHits = _ClaAclRuleHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 2, 1, 3),
    _ClaAclRuleHits_Type()
)
claAclRuleHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    claAclRuleHits.setStatus("current")
if mibBuilder.loadTexts:
    claAclRuleHits.setDescription("This object indicates number of hits in the particular rule under the ACL. This object is cleared by setting the claAclCounterClear object.")
_ClaAclUrlTable_Object = MibTable
claAclUrlTable = _ClaAclUrlTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 3)
)
if mibBuilder.loadTexts:
    claAclUrlTable.setStatus("current")
if mibBuilder.loadTexts:
    claAclUrlTable.setDescription("This table represents the URL ACLs (Access Control Lists).")
_ClaAclUrlEntry_Object = MibTableRow
claAclUrlEntry = _ClaAclUrlEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 3, 1)
)
claAclUrlEntry.setIndexNames(
    (0, "CISCO-LWAPP-ACL-MIB", "claAclName"),
    (0, "CISCO-LWAPP-ACL-MIB", "claAclUrlIndex"),
)
if mibBuilder.loadTexts:
    claAclUrlEntry.setStatus("current")
if mibBuilder.loadTexts:
    claAclUrlEntry.setDescription("Each entry represents a conceptual row in this table. For each ACL rule of the controller, there will be a row. ")


class _ClaAclUrlIndex_Type(Unsigned32):
    """Custom type claAclUrlIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_ClaAclUrlIndex_Type.__name__ = "Unsigned32"
_ClaAclUrlIndex_Object = MibTableColumn
claAclUrlIndex = _ClaAclUrlIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 3, 1, 1),
    _ClaAclUrlIndex_Type()
)
claAclUrlIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    claAclUrlIndex.setStatus("current")
if mibBuilder.loadTexts:
    claAclUrlIndex.setDescription("This object represents index of the ACL URL. This can be updated to reset the sequence of the URL entries of an ACL.")
_ClaAclUrlName_Type = CiscoURLString
_ClaAclUrlName_Object = MibTableColumn
claAclUrlName = _ClaAclUrlName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 3, 1, 2),
    _ClaAclUrlName_Type()
)
claAclUrlName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claAclUrlName.setStatus("current")
if mibBuilder.loadTexts:
    claAclUrlName.setDescription("This object specifies URL used for ACL. This is used by ACL to permit or deny ")
_ClaAclUrlRowStatus_Type = RowStatus
_ClaAclUrlRowStatus_Object = MibTableColumn
claAclUrlRowStatus = _ClaAclUrlRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 3, 1, 3),
    _ClaAclUrlRowStatus_Type()
)
claAclUrlRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claAclUrlRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    claAclUrlRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_ClaUrlAclTable_Object = MibTable
claUrlAclTable = _ClaUrlAclTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 4)
)
if mibBuilder.loadTexts:
    claUrlAclTable.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclTable.setDescription("This table represents URL ACLs on the switch.")
_ClaUrlAclEntry_Object = MibTableRow
claUrlAclEntry = _ClaUrlAclEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 4, 1)
)
claUrlAclEntry.setIndexNames(
    (0, "CISCO-LWAPP-ACL-MIB", "claUrlAclName"),
)
if mibBuilder.loadTexts:
    claUrlAclEntry.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclEntry.setDescription("Each entry represents the attributes for cLlaUrlAclTable. An entry gets added to the table on creating a Url ACL. Only 64 Url-Acls can be configured")


class _ClaUrlAclName_Type(OctetString):
    """Custom type claUrlAclName based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_ClaUrlAclName_Type.__name__ = "OctetString"
_ClaUrlAclName_Object = MibTableColumn
claUrlAclName = _ClaUrlAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 4, 1, 1),
    _ClaUrlAclName_Type()
)
claUrlAclName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    claUrlAclName.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclName.setDescription("This object specifies name of the URL Access Control List.")


class _ClaUrlAclApplyMode_Type(Integer32):
    """Custom type claUrlAclApplyMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("notapplied", 1),
          ("applied", 2))
    )


_ClaUrlAclApplyMode_Type.__name__ = "Integer32"
_ClaUrlAclApplyMode_Object = MibTableColumn
claUrlAclApplyMode = _ClaUrlAclApplyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 4, 1, 2),
    _ClaUrlAclApplyMode_Type()
)
claUrlAclApplyMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claUrlAclApplyMode.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclApplyMode.setDescription("This object specifies the apply mode of the URL ACL on the switch. A value of notapplied(1) indicates that, URL ACL not applied. A value of applied(2) indicates that, URL ACL has been applied on the switch.")


class _ClaUrlAclCounterClear_Type(TruthValue):
    """Custom type claUrlAclCounterClear based on TruthValue"""
    defaultValue = 2


_ClaUrlAclCounterClear_Type.__name__ = "TruthValue"
_ClaUrlAclCounterClear_Object = MibTableColumn
claUrlAclCounterClear = _ClaUrlAclCounterClear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 4, 1, 3),
    _ClaUrlAclCounterClear_Type()
)
claUrlAclCounterClear.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claUrlAclCounterClear.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclCounterClear.setDescription("This object specifies the URL ACL counter clear value. A value of 'true' indicates that, URL ACL counters will be cleared. A value of 'false' indicates that, URL ACL counters will not be cleared.")
_ClaUrlAclRowStatus_Type = RowStatus
_ClaUrlAclRowStatus_Object = MibTableColumn
claUrlAclRowStatus = _ClaUrlAclRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 4, 1, 4),
    _ClaUrlAclRowStatus_Type()
)
claUrlAclRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claUrlAclRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclRowStatus.setDescription("This object specifies status column for this row and used to create and delete specific instances of rows in this table.")


class _ClaUrlAclListType_Type(Integer32):
    """Custom type claUrlAclListType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("whitelist", 1),
          ("blacklist", 2))
    )


_ClaUrlAclListType_Type.__name__ = "Integer32"
_ClaUrlAclListType_Object = MibTableColumn
claUrlAclListType = _ClaUrlAclListType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 4, 1, 5),
    _ClaUrlAclListType_Type()
)
claUrlAclListType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claUrlAclListType.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclListType.setDescription("This object specifies the URL ACL list type. A value of whitelist(1) indicates that, all the url configured in acl will only be permitted. A value of blacklist(2) indicates that, only rules specified in the acl will be denied")
_ClaUrlAclRuleTable_Object = MibTable
claUrlAclRuleTable = _ClaUrlAclRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 5)
)
if mibBuilder.loadTexts:
    claUrlAclRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclRuleTable.setDescription("This table represents URL ACL Rules.")
_ClaUrlAclRuleEntry_Object = MibTableRow
claUrlAclRuleEntry = _ClaUrlAclRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 5, 1)
)
claUrlAclRuleEntry.setIndexNames(
    (0, "CISCO-LWAPP-ACL-MIB", "claUrlAclName"),
    (0, "CISCO-LWAPP-ACL-MIB", "claUrlAclRuleIndex"),
)
if mibBuilder.loadTexts:
    claUrlAclRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclRuleEntry.setDescription("Each entry represents the attributes for claUrlAclRuleTable. An entry gets added to the table on creating a rule on URL ACL.In a given ACL there can only be 100 rules")
_ClaUrlAclRuleIndex_Type = Unsigned32
_ClaUrlAclRuleIndex_Object = MibTableColumn
claUrlAclRuleIndex = _ClaUrlAclRuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 5, 1, 1),
    _ClaUrlAclRuleIndex_Type()
)
claUrlAclRuleIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    claUrlAclRuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclRuleIndex.setDescription("This object represents the unique index of the URL ACL rule. This can be updated to reset the sequence of the rules of an URL ACL.")


class _ClaUrlAclRuleUrl_Type(OctetString):
    """Custom type claUrlAclRuleUrl based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_ClaUrlAclRuleUrl_Type.__name__ = "OctetString"
_ClaUrlAclRuleUrl_Object = MibTableColumn
claUrlAclRuleUrl = _ClaUrlAclRuleUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 5, 1, 2),
    _ClaUrlAclRuleUrl_Type()
)
claUrlAclRuleUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claUrlAclRuleUrl.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclRuleUrl.setDescription("This object specifies the URL of a rule.")


class _ClaUrlAclRuleAction_Type(Integer32):
    """Custom type claUrlAclRuleAction based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("deny", 1),
          ("permit", 2))
    )


_ClaUrlAclRuleAction_Type.__name__ = "Integer32"
_ClaUrlAclRuleAction_Object = MibTableColumn
claUrlAclRuleAction = _ClaUrlAclRuleAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 5, 1, 3),
    _ClaUrlAclRuleAction_Type()
)
claUrlAclRuleAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claUrlAclRuleAction.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclRuleAction.setDescription("This object specifies the permission mode of a rule. A value of deny(0) indicates that, URL is to be denied. A value of permit(1) indicates that, URL is to be permitted.")
_ClaUrlAclRuleHits_Type = Counter32
_ClaUrlAclRuleHits_Object = MibTableColumn
claUrlAclRuleHits = _ClaUrlAclRuleHits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 5, 1, 4),
    _ClaUrlAclRuleHits_Type()
)
claUrlAclRuleHits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    claUrlAclRuleHits.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclRuleHits.setDescription("This object indicates number of hits in the particular rule under the URL ACL.This object is cleared by setting the claUrlAclCounterClear object.")
_ClaUrlAclRuleRowStatus_Type = RowStatus
_ClaUrlAclRuleRowStatus_Object = MibTableColumn
claUrlAclRuleRowStatus = _ClaUrlAclRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 2, 5, 1, 5),
    _ClaUrlAclRuleRowStatus_Type()
)
claUrlAclRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    claUrlAclRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclRuleRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CiscoLwappControllerAclGeneral_ObjectIdentity = ObjectIdentity
ciscoLwappControllerAclGeneral = _CiscoLwappControllerAclGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 3)
)


class _ClaAclCounterEnable_Type(TruthValue):
    """Custom type claAclCounterEnable based on TruthValue"""
    defaultValue = 2


_ClaAclCounterEnable_Type.__name__ = "TruthValue"
_ClaAclCounterEnable_Object = MibScalar
claAclCounterEnable = _ClaAclCounterEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 3, 1),
    _ClaAclCounterEnable_Type()
)
claAclCounterEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claAclCounterEnable.setStatus("current")
if mibBuilder.loadTexts:
    claAclCounterEnable.setDescription("This object specifies the ACL Counters status if packets are hitting any of the ACLs that are configured on the controller. A value of 'true' indicates that ACL counter is enabled. A value of 'false' indicates that ACL counter is disabled.")
_ClaUrlAclExternalServerIpType_Type = InetAddressType
_ClaUrlAclExternalServerIpType_Object = MibScalar
claUrlAclExternalServerIpType = _ClaUrlAclExternalServerIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 3, 2),
    _ClaUrlAclExternalServerIpType_Type()
)
claUrlAclExternalServerIpType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claUrlAclExternalServerIpType.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclExternalServerIpType.setDescription("This object specifies the IP address type of External server to which the blocked URL will be redirected.")
_ClaUrlAclExternalServerIp_Type = InetAddress
_ClaUrlAclExternalServerIp_Object = MibScalar
claUrlAclExternalServerIp = _ClaUrlAclExternalServerIp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 1, 3, 3),
    _ClaUrlAclExternalServerIp_Type()
)
claUrlAclExternalServerIp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    claUrlAclExternalServerIp.setStatus("current")
if mibBuilder.loadTexts:
    claUrlAclExternalServerIp.setDescription("This object specifies the Ip address of External server to which the blocked URL will be redirected.")
_CiscoLwappAclMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappAclMIBConform = _CiscoLwappAclMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 2)
)
_CiscoLwappAclMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappAclMIBCompliances = _CiscoLwappAclMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 2, 1)
)
_CiscoLwappAclMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappAclMIBGroups = _CiscoLwappAclMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 2, 2)
)

# Managed Objects groups

ciscoLwappCpuAclGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 2, 2, 1)
)
ciscoLwappCpuAclGroup.setObjects(
      *(("CISCO-LWAPP-ACL-MIB", "claCpuAclName"),
        ("CISCO-LWAPP-ACL-MIB", "claCpuAclPacketApplicability"))
)
if mibBuilder.loadTexts:
    ciscoLwappCpuAclGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappCpuAclGroup.setDescription("This collection of objects represents the information about the general attributes of CPU ACL.")

ciscoLwappAclGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 2, 2, 2)
)
ciscoLwappAclGroup.setObjects(
      *(("CISCO-LWAPP-ACL-MIB", "claAclCounterEnable"),
        ("CISCO-LWAPP-ACL-MIB", "claAclCounterClear"),
        ("CISCO-LWAPP-ACL-MIB", "claAclRuleHits"),
        ("CISCO-LWAPP-ACL-MIB", "claAclCounterEnable"),
        ("CISCO-LWAPP-ACL-MIB", "claAclCounterClear"),
        ("CISCO-LWAPP-ACL-MIB", "claAclRuleHits"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclExternalServerIpType"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclExternalServerIp"),
        ("CISCO-LWAPP-ACL-MIB", "claAclUrlName"),
        ("CISCO-LWAPP-ACL-MIB", "claAclUrlRowStatus"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclApplyMode"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclCounterClear"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclRowStatus"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclListType"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclRuleUrl"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclRuleAction"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclRuleHits"),
        ("CISCO-LWAPP-ACL-MIB", "claUrlAclRuleRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoLwappAclGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoLwappAclGroup.setDescription("This collection of objects represents the information about the general attributes of controller ACL.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappAclMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 2, 1, 1)
)
ciscoLwappAclMIBCompliance.setObjects(
    ("CISCO-LWAPP-ACL-MIB", "ciscoLwappCpuAclGroup")
)
if mibBuilder.loadTexts:
    ciscoLwappAclMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoLwappAclMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappAclMIB module.")

ciscoLwappAclMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 577, 2, 1, 2)
)
ciscoLwappAclMIBComplianceRev1.setObjects(
      *(("CISCO-LWAPP-ACL-MIB", "ciscoLwappCpuAclGroup"),
        ("CISCO-LWAPP-ACL-MIB", "ciscoLwappAclGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappAclMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappAclMIBComplianceRev1.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappAclMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-ACL-MIB",
    **{"ciscoLwappAclMIB": ciscoLwappAclMIB,
       "ciscoLwappAclMIBNotifs": ciscoLwappAclMIBNotifs,
       "ciscoLwappAclMIBObjects": ciscoLwappAclMIBObjects,
       "ciscoLwappCpuAcl": ciscoLwappCpuAcl,
       "claCpuAclTable": claCpuAclTable,
       "claCpuAclEntry": claCpuAclEntry,
       "claCpuAclIndex": claCpuAclIndex,
       "claCpuAclName": claCpuAclName,
       "claCpuAclPacketApplicability": claCpuAclPacketApplicability,
       "ciscoLwappControllerAcl": ciscoLwappControllerAcl,
       "claAclTable": claAclTable,
       "claAclEntry": claAclEntry,
       "claAclName": claAclName,
       "claAclCounterClear": claAclCounterClear,
       "claAclRuleTable": claAclRuleTable,
       "claAclRuleEntry": claAclRuleEntry,
       "claAclRuleIndex": claAclRuleIndex,
       "claAclRuleHits": claAclRuleHits,
       "claAclUrlTable": claAclUrlTable,
       "claAclUrlEntry": claAclUrlEntry,
       "claAclUrlIndex": claAclUrlIndex,
       "claAclUrlName": claAclUrlName,
       "claAclUrlRowStatus": claAclUrlRowStatus,
       "claUrlAclTable": claUrlAclTable,
       "claUrlAclEntry": claUrlAclEntry,
       "claUrlAclName": claUrlAclName,
       "claUrlAclApplyMode": claUrlAclApplyMode,
       "claUrlAclCounterClear": claUrlAclCounterClear,
       "claUrlAclRowStatus": claUrlAclRowStatus,
       "claUrlAclListType": claUrlAclListType,
       "claUrlAclRuleTable": claUrlAclRuleTable,
       "claUrlAclRuleEntry": claUrlAclRuleEntry,
       "claUrlAclRuleIndex": claUrlAclRuleIndex,
       "claUrlAclRuleUrl": claUrlAclRuleUrl,
       "claUrlAclRuleAction": claUrlAclRuleAction,
       "claUrlAclRuleHits": claUrlAclRuleHits,
       "claUrlAclRuleRowStatus": claUrlAclRuleRowStatus,
       "ciscoLwappControllerAclGeneral": ciscoLwappControllerAclGeneral,
       "claAclCounterEnable": claAclCounterEnable,
       "claUrlAclExternalServerIpType": claUrlAclExternalServerIpType,
       "claUrlAclExternalServerIp": claUrlAclExternalServerIp,
       "ciscoLwappAclMIBConform": ciscoLwappAclMIBConform,
       "ciscoLwappAclMIBCompliances": ciscoLwappAclMIBCompliances,
       "ciscoLwappAclMIBCompliance": ciscoLwappAclMIBCompliance,
       "ciscoLwappAclMIBComplianceRev1": ciscoLwappAclMIBComplianceRev1,
       "ciscoLwappAclMIBGroups": ciscoLwappAclMIBGroups,
       "ciscoLwappCpuAclGroup": ciscoLwappCpuAclGroup,
       "ciscoLwappAclGroup": ciscoLwappAclGroup}
)
