# SNMP MIB module (DISMAN-NSLOOKUP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DISMAN-NSLOOKUP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:24:25 2026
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
 mib_2) = mibBuilder.importSymbols(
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
    "mib-2")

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

lookupMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 82)
)
if mibBuilder.loadTexts:
    lookupMIB.setRevisions(
        ("2000-09-21 00:00",)
    )
if mibBuilder.loadTexts:
    lookupMIB.setLastUpdated("200009210000Z")
if mibBuilder.loadTexts:
    lookupMIB.setOrganization("IETF Distributed Management Working Group")
if mibBuilder.loadTexts:
    lookupMIB.setContactInfo("Kenneth White International Business Machines Corporation Network Computing Software Division Research Triangle Park, NC, USA E-mail: wkenneth@us.ibm.com")
if mibBuilder.loadTexts:
    lookupMIB.setDescription("The Lookup MIB (DISMAN-NSLOOKUP-MIB) enables determination of either the name(s) corresponding to a host address or of the address(es) associated with a host name at a remote host.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_LookupObjects_ObjectIdentity = ObjectIdentity
lookupObjects = _LookupObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 82, 1)
)


class _LookupMaxConcurrentRequests_Type(Unsigned32):
    """Custom type lookupMaxConcurrentRequests based on Unsigned32"""
    defaultValue = 10


_LookupMaxConcurrentRequests_Type.__name__ = "Unsigned32"
_LookupMaxConcurrentRequests_Object = MibScalar
lookupMaxConcurrentRequests = _LookupMaxConcurrentRequests_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 1),
    _LookupMaxConcurrentRequests_Type()
)
lookupMaxConcurrentRequests.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lookupMaxConcurrentRequests.setStatus("current")
if mibBuilder.loadTexts:
    lookupMaxConcurrentRequests.setUnits("requests")
if mibBuilder.loadTexts:
    lookupMaxConcurrentRequests.setDescription("The maximum number of concurrent active lookup requests that are allowed within an agent implementation. A value of 0 for this object implies that there is no limit for the number of concurrent active requests in effect.")


class _LookupPurgeTime_Type(Unsigned32):
    """Custom type lookupPurgeTime based on Unsigned32"""
    defaultValue = 900

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 86400),
    )


_LookupPurgeTime_Type.__name__ = "Unsigned32"
_LookupPurgeTime_Object = MibScalar
lookupPurgeTime = _LookupPurgeTime_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 2),
    _LookupPurgeTime_Type()
)
lookupPurgeTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    lookupPurgeTime.setStatus("current")
if mibBuilder.loadTexts:
    lookupPurgeTime.setUnits("seconds")
if mibBuilder.loadTexts:
    lookupPurgeTime.setDescription("The amount of time to wait before automatically deleting an entry in the lookupCtlTable and any dependent lookupResultsTable entries after the lookup operation represented by an lookupCtlEntry has completed. An lookupCtEntry is considered complete when its lookupCtlOperStatus object has a value of completed(3).")
_LookupCtlTable_Object = MibTable
lookupCtlTable = _LookupCtlTable_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3)
)
if mibBuilder.loadTexts:
    lookupCtlTable.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlTable.setDescription("Defines the Lookup Control Table for providing the capability of performing a lookup operation, gethostbyname or gethostbyaddr, from a remote host.")
_LookupCtlEntry_Object = MibTableRow
lookupCtlEntry = _LookupCtlEntry_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3, 1)
)
lookupCtlEntry.setIndexNames(
    (0, "DISMAN-NSLOOKUP-MIB", "lookupCtlOwnerIndex"),
    (0, "DISMAN-NSLOOKUP-MIB", "lookupCtlOperationName"),
)
if mibBuilder.loadTexts:
    lookupCtlEntry.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlEntry.setDescription("Defines an entry in the lookupCtlTable. A lookupCtlEntry is initially indexed by lookupCtlOwnerIndex, which is of type SnmpAdminString, a textual convention that allows for use of the SNMPv3 View-Based Access Control Model (RFC 2575 [11], VACM) and also allows an management application to identify its entries. The second index element, lookupCtlOperationName, enables the same lookupCtlOwnerIndex entity to have multiple outstanding requests. The value of lookupCtlTargetAddressType determines which lookup function to perform. Specification of dns(16) as the value of this index implies that the gethostbyname function should be performed to determine the numeric addresses associated with a symbolic name via lookupResultsTable entries. Use of a value of either ipv4(1) or ipv6(2) implies that the gethostbyaddr function should be performed to determine the symbolic name(s) associated with a numeric address at a remote host.")


class _LookupCtlOwnerIndex_Type(SnmpAdminString):
    """Custom type lookupCtlOwnerIndex based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_LookupCtlOwnerIndex_Type.__name__ = "SnmpAdminString"
_LookupCtlOwnerIndex_Object = MibTableColumn
lookupCtlOwnerIndex = _LookupCtlOwnerIndex_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3, 1, 1),
    _LookupCtlOwnerIndex_Type()
)
lookupCtlOwnerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lookupCtlOwnerIndex.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlOwnerIndex.setDescription("To facilitate the provisioning of access control by a security administrator using the View-Based Access Control Model (RFC 2575, VACM) for tables in which multiple users may need to independently create or modify entries, the initial index is used as an 'owner index'. Such an initial index has a syntax of SnmpAdminString, and can thus be trivially mapped to a securityName or groupName as defined in VACM, in accordance with a security policy. When used in conjunction with such a security policy all entries in the table belonging to a particular user (or group) will have the same value for this initial index. For a given user's entries in a particular table, the object identifiers for the information in these entries will have the same subidentifiers (except for the 'column' subidentifier) up to the end of the encoded owner index. To configure VACM to permit access to this portion of the table, one would create vacmViewTreeFamilyTable entries with the value of vacmViewTreeFamilySubtree including the owner index portion, and vacmViewTreeFamilyMask 'wildcarding' the column subidentifier. More elaborate configurations are possible.")


class _LookupCtlOperationName_Type(SnmpAdminString):
    """Custom type lookupCtlOperationName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_LookupCtlOperationName_Type.__name__ = "SnmpAdminString"
_LookupCtlOperationName_Object = MibTableColumn
lookupCtlOperationName = _LookupCtlOperationName_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3, 1, 2),
    _LookupCtlOperationName_Type()
)
lookupCtlOperationName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lookupCtlOperationName.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlOperationName.setDescription("The name of a lookup operation. This is locally unique, within the scope of an lookupCtlOwnerIndex.")
_LookupCtlTargetAddressType_Type = InetAddressType
_LookupCtlTargetAddressType_Object = MibTableColumn
lookupCtlTargetAddressType = _LookupCtlTargetAddressType_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3, 1, 3),
    _LookupCtlTargetAddressType_Type()
)
lookupCtlTargetAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    lookupCtlTargetAddressType.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlTargetAddressType.setDescription("Specifies the type of address for either performing a gethostbyname or a gethostbyaddr function at a remote host. Specification of dns(16) as the value for this object means that the gethostbyname function should be performed to return one or more numeric addresses. Use of a value of either ipv4(1) or ipv6(2) means that the gethostbyaddr function should be used to return the symbolic names associated with a remote host.")
_LookupCtlTargetAddress_Type = InetAddress
_LookupCtlTargetAddress_Object = MibTableColumn
lookupCtlTargetAddress = _LookupCtlTargetAddress_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3, 1, 4),
    _LookupCtlTargetAddress_Type()
)
lookupCtlTargetAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    lookupCtlTargetAddress.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlTargetAddress.setDescription("Specifies the address used for a resolver lookup at a remote host. The corresponding lookupCtlAddressType objects determines its type as well as the function that can be requested. A value for this object MUST be set prior to transitioning its corresponding lookupCtlEntry to active(1) via lookupCtlRowStatus.")


class _LookupCtlOperStatus_Type(Integer32):
    """Custom type lookupCtlOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notStarted", 2),
          ("completed", 3))
    )


_LookupCtlOperStatus_Type.__name__ = "Integer32"
_LookupCtlOperStatus_Object = MibTableColumn
lookupCtlOperStatus = _LookupCtlOperStatus_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3, 1, 5),
    _LookupCtlOperStatus_Type()
)
lookupCtlOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lookupCtlOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlOperStatus.setDescription("Reflects the operational state of an lookupCtlEntry: enabled(1) - Operation is active. notStarted(2) - Operation has not been enabled. completed(3) - Operation has completed. An operation is automatically enabled(1) when its lookupCtlRowStatus object is transitioned to active(1) status. Until this occurs lookupCtlOperStatus MUST report a value of notStarted(2). After the lookup operation completes (success or failure) the value for lookupCtlOperStatus MUST be transitioned to completed(3).")
_LookupCtlTime_Type = Unsigned32
_LookupCtlTime_Object = MibTableColumn
lookupCtlTime = _LookupCtlTime_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3, 1, 6),
    _LookupCtlTime_Type()
)
lookupCtlTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lookupCtlTime.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    lookupCtlTime.setDescription("Reports the number of milliseconds that a lookup operation required to be completed at a remote host. Completed means operation failure as well as success.")
_LookupCtlRc_Type = Integer32
_LookupCtlRc_Object = MibTableColumn
lookupCtlRc = _LookupCtlRc_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3, 1, 7),
    _LookupCtlRc_Type()
)
lookupCtlRc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lookupCtlRc.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlRc.setDescription("The system specific return code from a lookup operation. All implementations MUST return a value of 0 for this object when the remote lookup operation succeeds. A non-zero value for this objects indicates failure. It is recommended that implementations that support errno use it as the value of this object to aid a management application in determining the cause of failure.")
_LookupCtlRowStatus_Type = RowStatus
_LookupCtlRowStatus_Object = MibTableColumn
lookupCtlRowStatus = _LookupCtlRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 3, 1, 8),
    _LookupCtlRowStatus_Type()
)
lookupCtlRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    lookupCtlRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    lookupCtlRowStatus.setReference("See definition of RowStatus in RFC 2579, 'Textual Conventions for SMIv2.'")
if mibBuilder.loadTexts:
    lookupCtlRowStatus.setDescription("This object allows entries to be created and deleted in the lookupCtlTable. A remote lookup operation is started when an entry in this table is created via an SNMP SET request and the entry is activated. This occurs by setting the value of this object to CreateAndGo(4) during row creation or by setting this object to active(1) after the row is created. A value MUST be specified for lookupCtlTargetAddress prior to a transition to active(1) state being accepted. A remote lookup operation starts when its entry first becomes active(1). Transitions in and out of active(1) state have no effect on the operational behavior of a remote lookup operation, with the exception that deletion of an entry in this table by setting its RowStatus object to destroy(6) will stop an active remote lookup operation. The operational state of a remote lookup operation can be determined by examination of its lookupCtlOperStatus object.")
_LookupResultsTable_Object = MibTable
lookupResultsTable = _LookupResultsTable_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 4)
)
if mibBuilder.loadTexts:
    lookupResultsTable.setStatus("current")
if mibBuilder.loadTexts:
    lookupResultsTable.setDescription("Defines the Lookup Results Table for providing the capability of determining the results of a operation at a remote host. One or more entries are added to the lookupResultsTable when a lookup operation, as reflected by an lookupCtlEntry, completes successfully. All entries related to a successful lookup operation MUST be added to the lookupResultsTable at the same time that the associating lookupCtlOperStatus object is transitioned to completed(2). The number of entries added depends on the results determined for a particular lookup operation. All entries associated with an lookupCtlEntry are removed when the lookupCtlEntry is deleted. A remote host can be multi-homed and have more than one IP address associated with it (gethostbyname results) and/or it can have more than one symbolic name (gethostbyaddr results). The gethostbyaddr function is called with a host address as its parameter and is used primarily to determine a symbolic name to associate with the host address. Entries in the lookupResultsTable MUST be made for each host name returned. The official host name MUST be assigned a lookupResultsIndex of 1. The gethostbyname function is called with a symbolic host name and is used primarily to retrieve a host address. If possible the primary host address SHOULD be assigned a lookupResultsIndex of 1.")
_LookupResultsEntry_Object = MibTableRow
lookupResultsEntry = _LookupResultsEntry_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 4, 1)
)
lookupResultsEntry.setIndexNames(
    (0, "DISMAN-NSLOOKUP-MIB", "lookupCtlOwnerIndex"),
    (0, "DISMAN-NSLOOKUP-MIB", "lookupCtlOperationName"),
    (0, "DISMAN-NSLOOKUP-MIB", "lookupResultsIndex"),
)
if mibBuilder.loadTexts:
    lookupResultsEntry.setStatus("current")
if mibBuilder.loadTexts:
    lookupResultsEntry.setDescription("Defines an entry in the lookupResultsTable. The first two index elements identify the lookupCtlEntry that a lookupResultsEntry belongs to. The third index element selects a single lookup operation result.")


class _LookupResultsIndex_Type(Unsigned32):
    """Custom type lookupResultsIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_LookupResultsIndex_Type.__name__ = "Unsigned32"
_LookupResultsIndex_Object = MibTableColumn
lookupResultsIndex = _LookupResultsIndex_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 4, 1, 1),
    _LookupResultsIndex_Type()
)
lookupResultsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    lookupResultsIndex.setStatus("current")
if mibBuilder.loadTexts:
    lookupResultsIndex.setDescription("Entries in the lookupResultsTable are created when the result of a lookup operation is determined. Entries MUST be stored in the lookupResultsTable in the order that they are retrieved. Values assigned to lookupResultsIndex MUST start at 1 and increase in order.")
_LookupResultsAddressType_Type = InetAddressType
_LookupResultsAddressType_Object = MibTableColumn
lookupResultsAddressType = _LookupResultsAddressType_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 4, 1, 2),
    _LookupResultsAddressType_Type()
)
lookupResultsAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lookupResultsAddressType.setStatus("current")
if mibBuilder.loadTexts:
    lookupResultsAddressType.setDescription("Indicates the type of result of a remote lookup operation. A value of unknown(0) implies that either the operation hasn't been started or that it has failed.")
_LookupResultsAddress_Type = InetAddress
_LookupResultsAddress_Object = MibTableColumn
lookupResultsAddress = _LookupResultsAddress_Object(
    (1, 3, 6, 1, 2, 1, 82, 1, 4, 1, 3),
    _LookupResultsAddress_Type()
)
lookupResultsAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    lookupResultsAddress.setStatus("current")
if mibBuilder.loadTexts:
    lookupResultsAddress.setDescription("Reflects a result for a remote lookup operation as per the value of lookupResultsAddressType.")
_LookupConformance_ObjectIdentity = ObjectIdentity
lookupConformance = _LookupConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 82, 2)
)
_LookupCompliances_ObjectIdentity = ObjectIdentity
lookupCompliances = _LookupCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 82, 2, 1)
)
_LookupGroups_ObjectIdentity = ObjectIdentity
lookupGroups = _LookupGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 82, 2, 2)
)

# Managed Objects groups

lookupGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 82, 2, 2, 1)
)
lookupGroup.setObjects(
      *(("DISMAN-NSLOOKUP-MIB", "lookupMaxConcurrentRequests"),
        ("DISMAN-NSLOOKUP-MIB", "lookupPurgeTime"),
        ("DISMAN-NSLOOKUP-MIB", "lookupCtlOperStatus"),
        ("DISMAN-NSLOOKUP-MIB", "lookupCtlTargetAddressType"),
        ("DISMAN-NSLOOKUP-MIB", "lookupCtlTargetAddress"),
        ("DISMAN-NSLOOKUP-MIB", "lookupCtlTime"),
        ("DISMAN-NSLOOKUP-MIB", "lookupCtlRc"),
        ("DISMAN-NSLOOKUP-MIB", "lookupCtlRowStatus"),
        ("DISMAN-NSLOOKUP-MIB", "lookupResultsAddressType"),
        ("DISMAN-NSLOOKUP-MIB", "lookupResultsAddress"))
)
if mibBuilder.loadTexts:
    lookupGroup.setStatus("current")
if mibBuilder.loadTexts:
    lookupGroup.setDescription("The group of objects that comprise the remote Lookup operation.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

lookupCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 82, 2, 1, 1)
)
lookupCompliance.setObjects(
    ("DISMAN-NSLOOKUP-MIB", "lookupGroup")
)
if mibBuilder.loadTexts:
    lookupCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    lookupCompliance.setDescription("The compliance statement for the DISMAN-NSLOOKUP-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DISMAN-NSLOOKUP-MIB",
    **{"lookupMIB": lookupMIB,
       "lookupObjects": lookupObjects,
       "lookupMaxConcurrentRequests": lookupMaxConcurrentRequests,
       "lookupPurgeTime": lookupPurgeTime,
       "lookupCtlTable": lookupCtlTable,
       "lookupCtlEntry": lookupCtlEntry,
       "lookupCtlOwnerIndex": lookupCtlOwnerIndex,
       "lookupCtlOperationName": lookupCtlOperationName,
       "lookupCtlTargetAddressType": lookupCtlTargetAddressType,
       "lookupCtlTargetAddress": lookupCtlTargetAddress,
       "lookupCtlOperStatus": lookupCtlOperStatus,
       "lookupCtlTime": lookupCtlTime,
       "lookupCtlRc": lookupCtlRc,
       "lookupCtlRowStatus": lookupCtlRowStatus,
       "lookupResultsTable": lookupResultsTable,
       "lookupResultsEntry": lookupResultsEntry,
       "lookupResultsIndex": lookupResultsIndex,
       "lookupResultsAddressType": lookupResultsAddressType,
       "lookupResultsAddress": lookupResultsAddress,
       "lookupConformance": lookupConformance,
       "lookupCompliances": lookupCompliances,
       "lookupCompliance": lookupCompliance,
       "lookupGroups": lookupGroups,
       "lookupGroup": lookupGroup}
)
