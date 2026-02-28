# SNMP MIB module (CISCO-LWAPP-NBAR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LWAPP-NBAR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:46:45 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoLwappNbarMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 841)
)
if mibBuilder.loadTexts:
    ciscoLwappNbarMIB.setRevisions(
        ("2018-02-08 00:00",
         "2017-04-27 00:00",
         "2012-06-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLwappNbarMIB.setLastUpdated("201802080000Z")
if mibBuilder.loadTexts:
    ciscoLwappNbarMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoLwappNbarMIB.setContactInfo("Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoLwappNbarMIB.setDescription("NBAR - Network Based Application Recognition is an intelligent classification engine that recognizes applications that are static (which use fixed TCP or UDP port numbers), and stateful (which dynamically assign TCP or UDP port numbers). The relationship between CC and the LWAPP APs can be depicted as follows: +......+ +......+ +......+ +......+ + + + + + + + + + CC + + CC + + CC + + CC + + + + + + + + + +......+ +......+ +......+ +......+ .. . . . .. . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + AP + + AP + + AP + + AP + + AP + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ . . . . . . . . . . . . . . . . . . . . . . . . +......+ +......+ +......+ +......+ +......+ + + + + + + + + + + + MN + + MN + + MN + + MN + + MN + + + + + + + + + + + +......+ +......+ +......+ +......+ +......+ GLOSSARY Access Point ( AP ) An entity that contains an 802.11 medium access control ( MAC ) and physical layer ( PHY ) interface and provides access to the distribution services via the wireless medium for associated clients. LWAPP APs encapsulate all the 802.11 frames in LWAPP frames and sends it to the controller to which it is logically connected to. Central Controller ( CC ) The central entity that terminates the LWAPP protocol tunnel from the LWAPP APs. Throughout this MIB, this entity also referred to as 'controller'. Light Weight Access Point Protocol ( LWAPP ) This is a generic protocol that defines the communication between the Access Points and the controllers. Mobile Node ( MN ) A roaming 802.11 wireless device in a wireless network associated with an access point. AVC - Application Visibility and Control. The client application or protocol statistics and control.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoLwappNbarMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoLwappNbarMIBNotifs = _CiscoLwappNbarMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 0)
)
_CiscoLwappNbarMIBObjects_ObjectIdentity = ObjectIdentity
ciscoLwappNbarMIBObjects = _CiscoLwappNbarMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1)
)
_CiscoLwappNbarTableObjects_ObjectIdentity = ObjectIdentity
ciscoLwappNbarTableObjects = _CiscoLwappNbarTableObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1)
)
_CLNbarAVCProfileTable_Object = MibTable
cLNbarAVCProfileTable = _CLNbarAVCProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cLNbarAVCProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCProfileTable.setDescription("This table represents the information about application visibility and control (AVC) profiles.")
_CLNbarAVCProfileEntry_Object = MibTableRow
cLNbarAVCProfileEntry = _CLNbarAVCProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 1, 1)
)
cLNbarAVCProfileEntry.setIndexNames(
    (0, "CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProfileName"),
)
if mibBuilder.loadTexts:
    cLNbarAVCProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCProfileEntry.setDescription("An entry containing the configuration attributes of application visibility and control.")


class _CLNbarAVCProfileName_Type(SnmpAdminString):
    """Custom type cLNbarAVCProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLNbarAVCProfileName_Type.__name__ = "SnmpAdminString"
_CLNbarAVCProfileName_Object = MibTableColumn
cLNbarAVCProfileName = _CLNbarAVCProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 1, 1, 1),
    _CLNbarAVCProfileName_Type()
)
cLNbarAVCProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLNbarAVCProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCProfileName.setDescription("This object represents the AVC profile name.")
_CLNbarAVCProfileRowStatus_Type = RowStatus
_CLNbarAVCProfileRowStatus_Object = MibTableColumn
cLNbarAVCProfileRowStatus = _CLNbarAVCProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 1, 1, 2),
    _CLNbarAVCProfileRowStatus_Type()
)
cLNbarAVCProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCProfileRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLNbarAVCRuleTable_Object = MibTable
cLNbarAVCRuleTable = _CLNbarAVCRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cLNbarAVCRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleTable.setDescription("This table represents the information about AVC rule for a given profile and application.")
_CLNbarAVCRuleEntry_Object = MibTableRow
cLNbarAVCRuleEntry = _CLNbarAVCRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2, 1)
)
cLNbarAVCRuleEntry.setIndexNames(
    (0, "CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProfileName"),
    (0, "CISCO-LWAPP-NBAR-MIB", "cLNbarAVCRuleApplicationName"),
)
if mibBuilder.loadTexts:
    cLNbarAVCRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleEntry.setDescription("An entry containing the configuration attributes of AVC rule.")


class _CLNbarAVCRuleProfileName_Type(SnmpAdminString):
    """Custom type cLNbarAVCRuleProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLNbarAVCRuleProfileName_Type.__name__ = "SnmpAdminString"
_CLNbarAVCRuleProfileName_Object = MibTableColumn
cLNbarAVCRuleProfileName = _CLNbarAVCRuleProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2, 1, 1),
    _CLNbarAVCRuleProfileName_Type()
)
cLNbarAVCRuleProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLNbarAVCRuleProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleProfileName.setDescription("This object represents the AVC profile name.")
_CLNbarAVCRuleApplicationName_Type = SnmpAdminString
_CLNbarAVCRuleApplicationName_Object = MibTableColumn
cLNbarAVCRuleApplicationName = _CLNbarAVCRuleApplicationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2, 1, 2),
    _CLNbarAVCRuleApplicationName_Type()
)
cLNbarAVCRuleApplicationName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLNbarAVCRuleApplicationName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleApplicationName.setDescription("This object represents the name of application or protocol of AVC rule. For Default Application Rule, Application Name should be configured as class-default.")
_CLNbarAVCRuleApplicationGroupName_Type = SnmpAdminString
_CLNbarAVCRuleApplicationGroupName_Object = MibTableColumn
cLNbarAVCRuleApplicationGroupName = _CLNbarAVCRuleApplicationGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2, 1, 3),
    _CLNbarAVCRuleApplicationGroupName_Type()
)
cLNbarAVCRuleApplicationGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCRuleApplicationGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleApplicationGroupName.setDescription("This object specifies the name of application group of AVC rule.")


class _CLNbarAVCRuleApplicationAction_Type(Integer32):
    """Custom type cLNbarAVCRuleApplicationAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("drop", 2),
          ("mark", 3),
          ("ratelimit", 4))
    )


_CLNbarAVCRuleApplicationAction_Type.__name__ = "Integer32"
_CLNbarAVCRuleApplicationAction_Object = MibTableColumn
cLNbarAVCRuleApplicationAction = _CLNbarAVCRuleApplicationAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2, 1, 4),
    _CLNbarAVCRuleApplicationAction_Type()
)
cLNbarAVCRuleApplicationAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCRuleApplicationAction.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleApplicationAction.setDescription("This object specifies the action for the application or protocol of AVC rule. For class-default type, only mark option is allowed. drop - the corresponding application or protocol packets will be dropped. mark - the corresponding application or protocol packets will be marked with DSCP value specified by cLNbarAVCRuleDscpValue. ratelimit - the corresponding application or protocol packets will be rate limited with average and burst rate limit values sepcified by cLNbarAVCRuleAppAvgRateLimit.")
_CLNbarAVCRuleDscpValue_Type = Unsigned32
_CLNbarAVCRuleDscpValue_Object = MibTableColumn
cLNbarAVCRuleDscpValue = _CLNbarAVCRuleDscpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2, 1, 5),
    _CLNbarAVCRuleDscpValue_Type()
)
cLNbarAVCRuleDscpValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCRuleDscpValue.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleDscpValue.setDescription("This object specifies the DSCP value of AVC rule.")
_CLNbarAVCRuleRowStatus_Type = RowStatus
_CLNbarAVCRuleRowStatus_Object = MibTableColumn
cLNbarAVCRuleRowStatus = _CLNbarAVCRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2, 1, 6),
    _CLNbarAVCRuleRowStatus_Type()
)
cLNbarAVCRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLNbarAVCRuleAppAvgRateLimit_Type = Unsigned32
_CLNbarAVCRuleAppAvgRateLimit_Object = MibTableColumn
cLNbarAVCRuleAppAvgRateLimit = _CLNbarAVCRuleAppAvgRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2, 1, 7),
    _CLNbarAVCRuleAppAvgRateLimit_Type()
)
cLNbarAVCRuleAppAvgRateLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCRuleAppAvgRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleAppAvgRateLimit.setDescription("This object specifies the application average data rate limit of AVC rule.")
_CLNbarAVCRuleAppBurstRateLimit_Type = Unsigned32
_CLNbarAVCRuleAppBurstRateLimit_Object = MibTableColumn
cLNbarAVCRuleAppBurstRateLimit = _CLNbarAVCRuleAppBurstRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 2, 1, 8),
    _CLNbarAVCRuleAppBurstRateLimit_Type()
)
cLNbarAVCRuleAppBurstRateLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCRuleAppBurstRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCRuleAppBurstRateLimit.setDescription("This object specifies the application burst data rate limit of AVC rule.")
_CLNbarAVCFlexProfileTable_Object = MibTable
cLNbarAVCFlexProfileTable = _CLNbarAVCFlexProfileTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileTable.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileTable.setDescription("This table represents the information about flex application visibility and control (AVC) profiles.")
_CLNbarAVCFlexProfileEntry_Object = MibTableRow
cLNbarAVCFlexProfileEntry = _CLNbarAVCFlexProfileEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 3, 1)
)
cLNbarAVCFlexProfileEntry.setIndexNames(
    (0, "CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexProfileName"),
)
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileEntry.setDescription("An entry containing the configuration attributes of application visibility and control for NBAR.")


class _CLNbarAVCFlexProfileName_Type(SnmpAdminString):
    """Custom type cLNbarAVCFlexProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLNbarAVCFlexProfileName_Type.__name__ = "SnmpAdminString"
_CLNbarAVCFlexProfileName_Object = MibTableColumn
cLNbarAVCFlexProfileName = _CLNbarAVCFlexProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 3, 1, 1),
    _CLNbarAVCFlexProfileName_Type()
)
cLNbarAVCFlexProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileName.setDescription("This object represents the AVC flex profile name.")


class _CLNbarAVCFlexProfileApply_Type(Integer32):
    """Custom type cLNbarAVCFlexProfileApply based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("modified", 0),
          ("apply", 1))
    )


_CLNbarAVCFlexProfileApply_Type.__name__ = "Integer32"
_CLNbarAVCFlexProfileApply_Object = MibTableColumn
cLNbarAVCFlexProfileApply = _CLNbarAVCFlexProfileApply_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 3, 1, 2),
    _CLNbarAVCFlexProfileApply_Type()
)
cLNbarAVCFlexProfileApply.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileApply.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileApply.setDescription("This object is used to push AVC flex profile configured on controller to AP. modified(1) - Indicates AVC flex profile is in modified state and is not yet applied.This value is not settable. apply(2) - Indicates AVC flex profile will be applied to AP.")
_CLNbarAVCFlexProfileRowStatus_Type = RowStatus
_CLNbarAVCFlexProfileRowStatus_Object = MibTableColumn
cLNbarAVCFlexProfileRowStatus = _CLNbarAVCFlexProfileRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 3, 1, 3),
    _CLNbarAVCFlexProfileRowStatus_Type()
)
cLNbarAVCFlexProfileRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProfileRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLNbarAVCFlexRuleTable_Object = MibTable
cLNbarAVCFlexRuleTable = _CLNbarAVCFlexRuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleTable.setDescription("This table represents the information about flex AVC rule.")
_CLNbarAVCFlexRuleEntry_Object = MibTableRow
cLNbarAVCFlexRuleEntry = _CLNbarAVCFlexRuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4, 1)
)
cLNbarAVCFlexRuleEntry.setIndexNames(
    (0, "CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexProfileName"),
    (0, "CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexRuleApplicationName"),
)
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleEntry.setDescription("An entry containing the configuration attributes of AVC rule.")


class _CLNbarAVCFlexRuleProfileName_Type(SnmpAdminString):
    """Custom type cLNbarAVCFlexRuleProfileName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CLNbarAVCFlexRuleProfileName_Type.__name__ = "SnmpAdminString"
_CLNbarAVCFlexRuleProfileName_Object = MibTableColumn
cLNbarAVCFlexRuleProfileName = _CLNbarAVCFlexRuleProfileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4, 1, 1),
    _CLNbarAVCFlexRuleProfileName_Type()
)
cLNbarAVCFlexRuleProfileName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleProfileName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleProfileName.setDescription("This object represents the AVC profile name.")
_CLNbarAVCFlexRuleApplicationName_Type = SnmpAdminString
_CLNbarAVCFlexRuleApplicationName_Object = MibTableColumn
cLNbarAVCFlexRuleApplicationName = _CLNbarAVCFlexRuleApplicationName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4, 1, 2),
    _CLNbarAVCFlexRuleApplicationName_Type()
)
cLNbarAVCFlexRuleApplicationName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleApplicationName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleApplicationName.setDescription("This object represents the name of application or protocol of AVC flex rule. For Default Application Rule, Application Name should be configured as class-default.")
_CLNbarAVCFlexRuleApplicationGroupName_Type = SnmpAdminString
_CLNbarAVCFlexRuleApplicationGroupName_Object = MibTableColumn
cLNbarAVCFlexRuleApplicationGroupName = _CLNbarAVCFlexRuleApplicationGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4, 1, 3),
    _CLNbarAVCFlexRuleApplicationGroupName_Type()
)
cLNbarAVCFlexRuleApplicationGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleApplicationGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleApplicationGroupName.setDescription("This object specifies the name of application group of AVC flex rule.")


class _CLNbarAVCFlexRuleApplicationAction_Type(Integer32):
    """Custom type cLNbarAVCFlexRuleApplicationAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("drop", 2),
          ("mark", 3),
          ("ratelimit", 4))
    )


_CLNbarAVCFlexRuleApplicationAction_Type.__name__ = "Integer32"
_CLNbarAVCFlexRuleApplicationAction_Object = MibTableColumn
cLNbarAVCFlexRuleApplicationAction = _CLNbarAVCFlexRuleApplicationAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4, 1, 4),
    _CLNbarAVCFlexRuleApplicationAction_Type()
)
cLNbarAVCFlexRuleApplicationAction.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleApplicationAction.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleApplicationAction.setDescription("This object specifies the action for the application or protocol of AVC flex rule. For class-default type, only mark option is allowed. drop - the corresponding application or protocol packets will be dropped. mark - the corresponding application or protocol packets will be marked with DSCP value. ratelimit - the corresponding application or protocol packets will be rate limited with average and burst rate limit values.")
_CLNbarAVCFlexRuleDscpValue_Type = Unsigned32
_CLNbarAVCFlexRuleDscpValue_Object = MibTableColumn
cLNbarAVCFlexRuleDscpValue = _CLNbarAVCFlexRuleDscpValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4, 1, 5),
    _CLNbarAVCFlexRuleDscpValue_Type()
)
cLNbarAVCFlexRuleDscpValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleDscpValue.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleDscpValue.setDescription("This object specifies the DSCP value of AVC flex rule.")
_CLNbarAVCFlexRuleRowStatus_Type = RowStatus
_CLNbarAVCFlexRuleRowStatus_Object = MibTableColumn
cLNbarAVCFlexRuleRowStatus = _CLNbarAVCFlexRuleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4, 1, 6),
    _CLNbarAVCFlexRuleRowStatus_Type()
)
cLNbarAVCFlexRuleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleRowStatus.setDescription("This is the status column for this row and is used to create and delete specific instances of rows in this table.")
_CLNbarAVCFlexRuleAppAvgRateLimit_Type = Unsigned32
_CLNbarAVCFlexRuleAppAvgRateLimit_Object = MibTableColumn
cLNbarAVCFlexRuleAppAvgRateLimit = _CLNbarAVCFlexRuleAppAvgRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4, 1, 7),
    _CLNbarAVCFlexRuleAppAvgRateLimit_Type()
)
cLNbarAVCFlexRuleAppAvgRateLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleAppAvgRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleAppAvgRateLimit.setDescription("This object specifies the application average data rate limit of AVC flex rule.")
_CLNbarAVCFlexRuleAppBurstRateLimit_Type = Unsigned32
_CLNbarAVCFlexRuleAppBurstRateLimit_Object = MibTableColumn
cLNbarAVCFlexRuleAppBurstRateLimit = _CLNbarAVCFlexRuleAppBurstRateLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 1, 4, 1, 8),
    _CLNbarAVCFlexRuleAppBurstRateLimit_Type()
)
cLNbarAVCFlexRuleAppBurstRateLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleAppBurstRateLimit.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexRuleAppBurstRateLimit.setDescription("This object specifies the application burst data rate limit of AVC flex rule.")
_CiscoLwappNbarGlobalObjects_ObjectIdentity = ObjectIdentity
ciscoLwappNbarGlobalObjects = _CiscoLwappNbarGlobalObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 2)
)
_CLNbarAVCEngineVersion_Type = OctetString
_CLNbarAVCEngineVersion_Object = MibScalar
cLNbarAVCEngineVersion = _CLNbarAVCEngineVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 2, 1),
    _CLNbarAVCEngineVersion_Type()
)
cLNbarAVCEngineVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLNbarAVCEngineVersion.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCEngineVersion.setDescription("This object represents the AVC engine version.")
_CLNbarAVCProtoPackName_Type = OctetString
_CLNbarAVCProtoPackName_Object = MibScalar
cLNbarAVCProtoPackName = _CLNbarAVCProtoPackName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 2, 2),
    _CLNbarAVCProtoPackName_Type()
)
cLNbarAVCProtoPackName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLNbarAVCProtoPackName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCProtoPackName.setDescription("This object represents the AVC protocol pack name.")
_CLNbarAVCProtoPackVer_Type = OctetString
_CLNbarAVCProtoPackVer_Object = MibScalar
cLNbarAVCProtoPackVer = _CLNbarAVCProtoPackVer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 2, 3),
    _CLNbarAVCProtoPackVer_Type()
)
cLNbarAVCProtoPackVer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLNbarAVCProtoPackVer.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCProtoPackVer.setDescription("This object represents the AVC protocol pack version.")
_CLNbarAVCFlexEngineVersion_Type = OctetString
_CLNbarAVCFlexEngineVersion_Object = MibScalar
cLNbarAVCFlexEngineVersion = _CLNbarAVCFlexEngineVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 2, 4),
    _CLNbarAVCFlexEngineVersion_Type()
)
cLNbarAVCFlexEngineVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLNbarAVCFlexEngineVersion.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexEngineVersion.setDescription("This object represents the AVC flexconnect engine version.")
_CLNbarAVCFlexProtoPackName_Type = OctetString
_CLNbarAVCFlexProtoPackName_Object = MibScalar
cLNbarAVCFlexProtoPackName = _CLNbarAVCFlexProtoPackName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 2, 5),
    _CLNbarAVCFlexProtoPackName_Type()
)
cLNbarAVCFlexProtoPackName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProtoPackName.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProtoPackName.setDescription("This object represents the AVC flexconnect protocol pack name.")
_CLNbarAVCFlexProtoPackVer_Type = OctetString
_CLNbarAVCFlexProtoPackVer_Object = MibScalar
cLNbarAVCFlexProtoPackVer = _CLNbarAVCFlexProtoPackVer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 1, 2, 6),
    _CLNbarAVCFlexProtoPackVer_Type()
)
cLNbarAVCFlexProtoPackVer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProtoPackVer.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarAVCFlexProtoPackVer.setDescription("This object represents the AVC flexconnect protocol pack version.")
_CiscoLwappNbarMIBConform_ObjectIdentity = ObjectIdentity
ciscoLwappNbarMIBConform = _CiscoLwappNbarMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 2)
)
_CiscoLwappNbarMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoLwappNbarMIBCompliances = _CiscoLwappNbarMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 2, 1)
)
_CiscoLwappNbarMIBGroups_ObjectIdentity = ObjectIdentity
ciscoLwappNbarMIBGroups = _CiscoLwappNbarMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 2, 2)
)

# Managed Objects groups

cLNbarConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 2, 2, 1)
)
cLNbarConfigGroup.setObjects(
      *(("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProfileName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProfileRowStatus"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCRuleProfileName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCRuleApplicationName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCRuleApplicationGroupName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCRuleApplicationAction"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCRuleDscpValue"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCRuleRowStatus"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexProfileName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexProfileRowStatus"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexRuleProfileName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexRuleApplicationName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexRuleApplicationGroupName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexRuleApplicationAction"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexRuleDscpValue"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexRuleRowStatus"))
)
if mibBuilder.loadTexts:
    cLNbarConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarConfigGroup.setDescription("This is a collection of objects which can be configured to control NBAR parameters.")

cLNbarGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 2, 2, 2)
)
cLNbarGlobalGroup.setObjects(
      *(("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCEngineVersion"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProtoPackVer"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProtoPackName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexEngineVersion"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexProtoPackVer"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCFlexProtoPackName"))
)
if mibBuilder.loadTexts:
    cLNbarGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cLNbarGlobalGroup.setDescription("This is a collection of global objects which can be configured to control NBAR parameters.")


# Notification objects

cLAVCProtoPackLoadNotifFailed = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 0, 1)
)
cLAVCProtoPackLoadNotifFailed.setObjects(
      *(("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProtoPackName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProtoPackVer"))
)
if mibBuilder.loadTexts:
    cLAVCProtoPackLoadNotifFailed.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cLAVCProtoPackLoadNotifFailed.setDescription("This notification is generated whenever a protocol pack download fails.")

cLAVCProtoPackLoadNotifSuccess = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 0, 2)
)
cLAVCProtoPackLoadNotifSuccess.setObjects(
      *(("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProtoPackName"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarAVCProtoPackVer"))
)
if mibBuilder.loadTexts:
    cLAVCProtoPackLoadNotifSuccess.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cLAVCProtoPackLoadNotifSuccess.setDescription("This notification is generated whenever a protocol pack download succeeds.")


# Notifications groups


# Agent capabilities


# Module compliance

ciscoLwappNbarMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 841, 2, 1, 1)
)
ciscoLwappNbarMIBCompliance.setObjects(
      *(("CISCO-LWAPP-NBAR-MIB", "cLNbarConfigGroup"),
        ("CISCO-LWAPP-NBAR-MIB", "cLNbarGlobalGroup"))
)
if mibBuilder.loadTexts:
    ciscoLwappNbarMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLwappNbarMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoLwappNbarMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LWAPP-NBAR-MIB",
    **{"ciscoLwappNbarMIB": ciscoLwappNbarMIB,
       "ciscoLwappNbarMIBNotifs": ciscoLwappNbarMIBNotifs,
       "cLAVCProtoPackLoadNotifFailed": cLAVCProtoPackLoadNotifFailed,
       "cLAVCProtoPackLoadNotifSuccess": cLAVCProtoPackLoadNotifSuccess,
       "ciscoLwappNbarMIBObjects": ciscoLwappNbarMIBObjects,
       "ciscoLwappNbarTableObjects": ciscoLwappNbarTableObjects,
       "cLNbarAVCProfileTable": cLNbarAVCProfileTable,
       "cLNbarAVCProfileEntry": cLNbarAVCProfileEntry,
       "cLNbarAVCProfileName": cLNbarAVCProfileName,
       "cLNbarAVCProfileRowStatus": cLNbarAVCProfileRowStatus,
       "cLNbarAVCRuleTable": cLNbarAVCRuleTable,
       "cLNbarAVCRuleEntry": cLNbarAVCRuleEntry,
       "cLNbarAVCRuleProfileName": cLNbarAVCRuleProfileName,
       "cLNbarAVCRuleApplicationName": cLNbarAVCRuleApplicationName,
       "cLNbarAVCRuleApplicationGroupName": cLNbarAVCRuleApplicationGroupName,
       "cLNbarAVCRuleApplicationAction": cLNbarAVCRuleApplicationAction,
       "cLNbarAVCRuleDscpValue": cLNbarAVCRuleDscpValue,
       "cLNbarAVCRuleRowStatus": cLNbarAVCRuleRowStatus,
       "cLNbarAVCRuleAppAvgRateLimit": cLNbarAVCRuleAppAvgRateLimit,
       "cLNbarAVCRuleAppBurstRateLimit": cLNbarAVCRuleAppBurstRateLimit,
       "cLNbarAVCFlexProfileTable": cLNbarAVCFlexProfileTable,
       "cLNbarAVCFlexProfileEntry": cLNbarAVCFlexProfileEntry,
       "cLNbarAVCFlexProfileName": cLNbarAVCFlexProfileName,
       "cLNbarAVCFlexProfileApply": cLNbarAVCFlexProfileApply,
       "cLNbarAVCFlexProfileRowStatus": cLNbarAVCFlexProfileRowStatus,
       "cLNbarAVCFlexRuleTable": cLNbarAVCFlexRuleTable,
       "cLNbarAVCFlexRuleEntry": cLNbarAVCFlexRuleEntry,
       "cLNbarAVCFlexRuleProfileName": cLNbarAVCFlexRuleProfileName,
       "cLNbarAVCFlexRuleApplicationName": cLNbarAVCFlexRuleApplicationName,
       "cLNbarAVCFlexRuleApplicationGroupName": cLNbarAVCFlexRuleApplicationGroupName,
       "cLNbarAVCFlexRuleApplicationAction": cLNbarAVCFlexRuleApplicationAction,
       "cLNbarAVCFlexRuleDscpValue": cLNbarAVCFlexRuleDscpValue,
       "cLNbarAVCFlexRuleRowStatus": cLNbarAVCFlexRuleRowStatus,
       "cLNbarAVCFlexRuleAppAvgRateLimit": cLNbarAVCFlexRuleAppAvgRateLimit,
       "cLNbarAVCFlexRuleAppBurstRateLimit": cLNbarAVCFlexRuleAppBurstRateLimit,
       "ciscoLwappNbarGlobalObjects": ciscoLwappNbarGlobalObjects,
       "cLNbarAVCEngineVersion": cLNbarAVCEngineVersion,
       "cLNbarAVCProtoPackName": cLNbarAVCProtoPackName,
       "cLNbarAVCProtoPackVer": cLNbarAVCProtoPackVer,
       "cLNbarAVCFlexEngineVersion": cLNbarAVCFlexEngineVersion,
       "cLNbarAVCFlexProtoPackName": cLNbarAVCFlexProtoPackName,
       "cLNbarAVCFlexProtoPackVer": cLNbarAVCFlexProtoPackVer,
       "ciscoLwappNbarMIBConform": ciscoLwappNbarMIBConform,
       "ciscoLwappNbarMIBCompliances": ciscoLwappNbarMIBCompliances,
       "ciscoLwappNbarMIBCompliance": ciscoLwappNbarMIBCompliance,
       "ciscoLwappNbarMIBGroups": ciscoLwappNbarMIBGroups,
       "cLNbarConfigGroup": cLNbarConfigGroup,
       "cLNbarGlobalGroup": cLNbarGlobalGroup}
)
