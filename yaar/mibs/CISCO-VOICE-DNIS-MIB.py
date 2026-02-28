# SNMP MIB module (CISCO-VOICE-DNIS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOICE-DNIS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:16:09 2026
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

ciscoVoiceDnisMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 219)
)
if mibBuilder.loadTexts:
    ciscoVoiceDnisMIB.setLastUpdated("200205010000Z")
if mibBuilder.loadTexts:
    ciscoVoiceDnisMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoiceDnisMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoiceDnisMIB.setDescription("The MIB module provides management support for Dialer Number Information Service (DNIS) mapping. A DNIS entry is associated with a Voice XML (VXML) page to provide audio play back features. Multiple DNIS entries can be grouped together to form a DNIS mapping with a unique map name. *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** DNIS - Dialer Number Information Service XML - Extensible Markup Language VXML - Voice XML URL - Uniform Resource Locator ")


# Types definitions


# TEXTUAL-CONVENTIONS



class DnisMapname(TextualConvention, OctetString):
    status = "current"
    displayHint = "32a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )

    if mibBuilder.loadTexts:
        description = "An identification for a DNIS map name or a DNIS name. A DNIS map name correspods to a group of individual DNIS names. The DNIS map names are unique in the system, and within each map name, individual DNIS names are unique. "


class CvE164String(TextualConvention, OctetString):
    status = "current"
    displayHint = "32a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )

    if mibBuilder.loadTexts:
        description = "A UTF-8 string limited to the character set defined for E.164, '0123456789*#,<quote>'. Note that <quote> represents the double quote which cannot be contained in a SMI description clause."


# MIB Managed Objects in the order of their OIDs

_CvDnisMIBObjects_ObjectIdentity = ObjectIdentity
cvDnisMIBObjects = _CvDnisMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1)
)
_CvDnisMap_ObjectIdentity = ObjectIdentity
cvDnisMap = _CvDnisMap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1)
)
_CvDnisMappingTable_Object = MibTable
cvDnisMappingTable = _CvDnisMappingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cvDnisMappingTable.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisMappingTable.setDescription("The table contains the map name and a url specifying a file name. The file contains DNIS entries that belong to the DNIS mapping. ")
_CvDnisMappingEntry_Object = MibTableRow
cvDnisMappingEntry = _CvDnisMappingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 1, 1)
)
cvDnisMappingEntry.setIndexNames(
    (1, "CISCO-VOICE-DNIS-MIB", "cvDnisMappingName"),
)
if mibBuilder.loadTexts:
    cvDnisMappingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisMappingEntry.setDescription("Information about a single DNIS mapping. There is a unique DNIS map name. New DNIS mapping can be created using cvDnisMappingStatus. The entry can be created with or without a file location specified by cvDnisMappingUrl. The mapping file contains DNIS name and VXML page per line. For example, a cvDnisMappingUrl could be tftp://someserver/dnismap.txt. This file is a text file and the content format is dnis <dnisname> url <urlname>. An example of the contents of the file itself can be dnis 18004251234 url http://www.b.com/p/vwelcome.vxml dnis 18004253421 url http://www.c.com/j/vxmlintf.vxml If a mapping file location is specified, then new rows corresponding to this map name are created and populated in cvDnisNodeTable from the contents of the file. The rows corresponding to this map name in cvDnisNodeTable cannot be created or modified or deleted but can be read. If a mapping file location is not specified in cvDnisMappingUrl, then individual DNIS entries corresponding to this map name can be created, modified and deleted in cvDnisNodeTable. Deleting an entry deletes all the related entries in cvDnisNodeTable. ")


class _CvDnisMappingName_Type(DnisMapname):
    """Custom type cvDnisMappingName based on DnisMapname"""
    subtypeSpec = DnisMapname.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 32),
    )


_CvDnisMappingName_Type.__name__ = "DnisMapname"
_CvDnisMappingName_Object = MibTableColumn
cvDnisMappingName = _CvDnisMappingName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 1, 1, 1),
    _CvDnisMappingName_Type()
)
cvDnisMappingName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvDnisMappingName.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisMappingName.setDescription("The name which uniquely identifies a DNIS mapping. ")


class _CvDnisMappingUrl_Type(DisplayString):
    """Custom type cvDnisMappingUrl based on DisplayString"""
    defaultValue = OctetString("")


_CvDnisMappingUrl_Type.__name__ = "DisplayString"
_CvDnisMappingUrl_Object = MibTableColumn
cvDnisMappingUrl = _CvDnisMappingUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 1, 1, 2),
    _CvDnisMappingUrl_Type()
)
cvDnisMappingUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvDnisMappingUrl.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisMappingUrl.setDescription("The url specifies a file location. The file contains individual DNIS entries that belong to the DNIS map name specified by cvDnisMappingName. Once a url is created and associated with a map name (the association is complete when the row is made active(1)), it cannot be modified while cvDnisMappingStatus is active. If a different url needs to be associated with the current map name, the row status should be made notInService(2) and this object has to be modified to associate a new url. When a new association is made all the DNIS entries corresponding to the old association will be deleted from the cvDnisNodeTable. The url is read when the row status is made active(1) or when the row status is active and the object cvDnisMappingRefresh is explicitly set to refresh(2). If the url is not accessible then a cvDnisMappingUrlInaccessible notification will be generted. ")


class _CvDnisMappingRefresh_Type(Integer32):
    """Custom type cvDnisMappingRefresh based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("refresh", 2))
    )


_CvDnisMappingRefresh_Type.__name__ = "Integer32"
_CvDnisMappingRefresh_Object = MibTableColumn
cvDnisMappingRefresh = _CvDnisMappingRefresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 1, 1, 3),
    _CvDnisMappingRefresh_Type()
)
cvDnisMappingRefresh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvDnisMappingRefresh.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisMappingRefresh.setDescription("Whenever there is a need to re-read the contents of the file specified by cvDnisMappingUrl, this object can be set to refresh(2). This will cause the contents of the file to be re-read and correspondingly update the cvDnisNodeTable. After the completion of this operation, the value of this object is reset to idle(1). The only operation allowed on this object is setting it to refresh(2). This can only be done when the current value is idle(1) and the rowstatus is active(1). idle - The refreshing process is idle and the user can modify this object to refresh. refresh - The refreshing process is currently busy and the user have to wait till the object becomes idle to issue new refresh. ")


class _CvDnisMappingUrlAccessError_Type(DisplayString):
    """Custom type cvDnisMappingUrlAccessError based on DisplayString"""
    defaultValue = OctetString("")


_CvDnisMappingUrlAccessError_Type.__name__ = "DisplayString"
_CvDnisMappingUrlAccessError_Object = MibTableColumn
cvDnisMappingUrlAccessError = _CvDnisMappingUrlAccessError_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 1, 1, 4),
    _CvDnisMappingUrlAccessError_Type()
)
cvDnisMappingUrlAccessError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvDnisMappingUrlAccessError.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisMappingUrlAccessError.setDescription("ASCII text describing the error on last access of the url specified in cvDnisMappingUrl. If the url access does not succeed, then this object is populated with an error message indicating the reason for failure. If the url access succeeds, this object is set to null string. ")
_CvDnisMappingStatus_Type = RowStatus
_CvDnisMappingStatus_Object = MibTableColumn
cvDnisMappingStatus = _CvDnisMappingStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 1, 1, 5),
    _CvDnisMappingStatus_Type()
)
cvDnisMappingStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvDnisMappingStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisMappingStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. When making the status active(1), if a valid cvDnisMappingUrl is present the contents of the url is downloaded and during that time cvDnisMappingRefresh is set to refresh(2). When cvDnisMappingRefresh is set to refresh(2), only the destroy(6) operation is allowed. ")
_CvDnisNodeTable_Object = MibTable
cvDnisNodeTable = _CvDnisNodeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cvDnisNodeTable.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisNodeTable.setDescription("The table contains a DNIS name and a url. The url is a pointer to a VXML page for the DNIS name. ")
_CvDnisNodeEntry_Object = MibTableRow
cvDnisNodeEntry = _CvDnisNodeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 2, 1)
)
cvDnisNodeEntry.setIndexNames(
    (0, "CISCO-VOICE-DNIS-MIB", "cvDnisMappingName"),
    (1, "CISCO-VOICE-DNIS-MIB", "cvDnisNumber"),
)
if mibBuilder.loadTexts:
    cvDnisNodeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisNodeEntry.setDescription("Each entry is a DNIS name and the location of the associated VXML page. New DNIS entries can be created or the existing entries can be modified or deleted only if the corresponding map name (defined in cvDnisMappingTable) does not have any file name provided in the cvDnisMappingUrl object. If a file name is provided in cvDnisMappingUrl corresponding to this entry's map name, then this row will have read permission only. ")
_CvDnisNumber_Type = CvE164String
_CvDnisNumber_Object = MibTableColumn
cvDnisNumber = _CvDnisNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 2, 1, 1),
    _CvDnisNumber_Type()
)
cvDnisNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cvDnisNumber.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisNumber.setDescription("The individual DNIS name. It is unique within a DNIS mapping. ")


class _CvDnisNodeUrl_Type(DisplayString):
    """Custom type cvDnisNodeUrl based on DisplayString"""
    defaultValue = OctetString("")


_CvDnisNodeUrl_Type.__name__ = "DisplayString"
_CvDnisNodeUrl_Object = MibTableColumn
cvDnisNodeUrl = _CvDnisNodeUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 2, 1, 2),
    _CvDnisNodeUrl_Type()
)
cvDnisNodeUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvDnisNodeUrl.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisNodeUrl.setDescription("The url specifies a VXML page. This page contains voice XML links to play audio data. This url which is a VXML page is not read immediately when the row is made active(1), but only when a call that requires the use of this DNIS comes through. ")
_CvDnisNodeModifiable_Type = TruthValue
_CvDnisNodeModifiable_Object = MibTableColumn
cvDnisNodeModifiable = _CvDnisNodeModifiable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 2, 1, 3),
    _CvDnisNodeModifiable_Type()
)
cvDnisNodeModifiable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cvDnisNodeModifiable.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisNodeModifiable.setDescription("This object specifies whether the object in a particular row is modifiable. The object is set to true(1) if the corresponding map name (defined in cvDnisMappingTable) does not have any file name provided in the cvDnisMappingUrl object. Otherwise this object is set to false(2) and the row becomes read only. ")
_CvDnisNodeStatus_Type = RowStatus
_CvDnisNodeStatus_Object = MibTableColumn
cvDnisNodeStatus = _CvDnisNodeStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 1, 1, 2, 1, 4),
    _CvDnisNodeStatus_Type()
)
cvDnisNodeStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvDnisNodeStatus.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisNodeStatus.setDescription("This object is used to create a new row or modify or delete an existing row in this table. The objects in a row can be modified or deleted while the row status is active(1) and cvDnisNodeModifiable is true(1). The row status cannot be set to notInService(2) or createAndWait(5). ")
_CvDnisMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cvDnisMIBNotificationPrefix = _CvDnisMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 2)
)
_CvDnisMIBNotifications_ObjectIdentity = ObjectIdentity
cvDnisMIBNotifications = _CvDnisMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 2, 0)
)
_CvDnisMIBConformance_ObjectIdentity = ObjectIdentity
cvDnisMIBConformance = _CvDnisMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 3)
)
_CvDnisMIBCompliances_ObjectIdentity = ObjectIdentity
cvDnisMIBCompliances = _CvDnisMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 3, 1)
)
_CvDnisMIBGroups_ObjectIdentity = ObjectIdentity
cvDnisMIBGroups = _CvDnisMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 3, 2)
)

# Managed Objects groups

cvDnisGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 3, 2, 1)
)
cvDnisGroup.setObjects(
      *(("CISCO-VOICE-DNIS-MIB", "cvDnisMappingUrl"),
        ("CISCO-VOICE-DNIS-MIB", "cvDnisMappingRefresh"),
        ("CISCO-VOICE-DNIS-MIB", "cvDnisMappingUrlAccessError"),
        ("CISCO-VOICE-DNIS-MIB", "cvDnisMappingStatus"),
        ("CISCO-VOICE-DNIS-MIB", "cvDnisNodeUrl"),
        ("CISCO-VOICE-DNIS-MIB", "cvDnisNodeModifiable"),
        ("CISCO-VOICE-DNIS-MIB", "cvDnisNodeStatus"))
)
if mibBuilder.loadTexts:
    cvDnisGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvDnisGroup.setDescription("A collection of objects provides a relation between a DNIS map name and the DNIS entries belonging to that map name. ")


# Notification objects

cvDnisMappingUrlInaccessible = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 2, 0, 1)
)
cvDnisMappingUrlInaccessible.setObjects(
      *(("CISCO-VOICE-DNIS-MIB", "cvDnisMappingUrl"),
        ("CISCO-VOICE-DNIS-MIB", "cvDnisMappingUrlAccessError"))
)
if mibBuilder.loadTexts:
    cvDnisMappingUrlInaccessible.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvDnisMappingUrlInaccessible.setDescription("Inaccessible DNIS mapping url notification. A cvDnisMappingUrlInaccessible notification is sent if the specified url is not accessible. ")


# Notifications groups

cvDnisNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 3, 2, 2)
)
cvDnisNotificationGroup.setObjects(
    ("CISCO-VOICE-DNIS-MIB", "cvDnisMappingUrlInaccessible")
)
if mibBuilder.loadTexts:
    cvDnisNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvDnisNotificationGroup.setDescription("The notifications for CISCO-VOICE-DNIS-MIB. ")


# Agent capabilities


# Module compliance

cvDnisMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 219, 3, 1, 1)
)
cvDnisMIBCompliance.setObjects(
      *(("CISCO-VOICE-DNIS-MIB", "cvDnisGroup"),
        ("CISCO-VOICE-DNIS-MIB", "cvDnisNotificationGroup"))
)
if mibBuilder.loadTexts:
    cvDnisMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvDnisMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO VOICE DNIS MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOICE-DNIS-MIB",
    **{"DnisMapname": DnisMapname,
       "CvE164String": CvE164String,
       "ciscoVoiceDnisMIB": ciscoVoiceDnisMIB,
       "cvDnisMIBObjects": cvDnisMIBObjects,
       "cvDnisMap": cvDnisMap,
       "cvDnisMappingTable": cvDnisMappingTable,
       "cvDnisMappingEntry": cvDnisMappingEntry,
       "cvDnisMappingName": cvDnisMappingName,
       "cvDnisMappingUrl": cvDnisMappingUrl,
       "cvDnisMappingRefresh": cvDnisMappingRefresh,
       "cvDnisMappingUrlAccessError": cvDnisMappingUrlAccessError,
       "cvDnisMappingStatus": cvDnisMappingStatus,
       "cvDnisNodeTable": cvDnisNodeTable,
       "cvDnisNodeEntry": cvDnisNodeEntry,
       "cvDnisNumber": cvDnisNumber,
       "cvDnisNodeUrl": cvDnisNodeUrl,
       "cvDnisNodeModifiable": cvDnisNodeModifiable,
       "cvDnisNodeStatus": cvDnisNodeStatus,
       "cvDnisMIBNotificationPrefix": cvDnisMIBNotificationPrefix,
       "cvDnisMIBNotifications": cvDnisMIBNotifications,
       "cvDnisMappingUrlInaccessible": cvDnisMappingUrlInaccessible,
       "cvDnisMIBConformance": cvDnisMIBConformance,
       "cvDnisMIBCompliances": cvDnisMIBCompliances,
       "cvDnisMIBCompliance": cvDnisMIBCompliance,
       "cvDnisMIBGroups": cvDnisMIBGroups,
       "cvDnisGroup": cvDnisGroup,
       "cvDnisNotificationGroup": cvDnisNotificationGroup}
)
