# SNMP MIB module (CISCO-IGMP-FILTER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IGMP-FILTER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:10 2026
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
 TextualConvention,
 TestAndIncr,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TestAndIncr",
    "TruthValue")


# MODULE-IDENTITY

ciscoIGMPFilterMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 238)
)
if mibBuilder.loadTexts:
    ciscoIGMPFilterMIB.setRevisions(
        ("2005-11-29 00:00",
         "2002-05-09 00:00",
         "2001-11-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIGMPFilterMIB.setLastUpdated("200511290000Z")
if mibBuilder.loadTexts:
    ciscoIGMPFilterMIB.setOrganization("Cisco Systems, Inc")
if mibBuilder.loadTexts:
    ciscoIGMPFilterMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS Email: cs-ipmulticast@cisco.com")
if mibBuilder.loadTexts:
    ciscoIGMPFilterMIB.setDescription("IGMP Filter configuration MIB. This MIB provides a mechanism for users to configure the system to intercept IGMP joins for IP Multicast groups identified in this MIB and only allow certain ports to join certain multicast groups.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIgmpFilterMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIgmpFilterMIBObjects = _CiscoIgmpFilterMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1)
)
_CIgmpFilterGeneral_ObjectIdentity = ObjectIdentity
cIgmpFilterGeneral = _CIgmpFilterGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 1)
)


class _CIgmpFilterEnable_Type(TruthValue):
    """Custom type cIgmpFilterEnable based on TruthValue"""
    defaultValue = 2


_CIgmpFilterEnable_Type.__name__ = "TruthValue"
_CIgmpFilterEnable_Object = MibScalar
cIgmpFilterEnable = _CIgmpFilterEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 1, 1),
    _CIgmpFilterEnable_Type()
)
cIgmpFilterEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterEnable.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEnable.setDescription("This object controls whether the IGMP filtering is enabled on the device. A false(2) value will prevent the IGMP filtering action on the device.")
_CIgmpFilterMaxProfiles_Type = Unsigned32
_CIgmpFilterMaxProfiles_Object = MibScalar
cIgmpFilterMaxProfiles = _CIgmpFilterMaxProfiles_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 1, 2),
    _CIgmpFilterMaxProfiles_Type()
)
cIgmpFilterMaxProfiles.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIgmpFilterMaxProfiles.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterMaxProfiles.setUnits("profiles")
if mibBuilder.loadTexts:
    cIgmpFilterMaxProfiles.setDescription("Indicates the maximum number of profiles supported by this device. A value of zero indicates no limitation on the number of profiles.")
_CIgmpFilterInfo_ObjectIdentity = ObjectIdentity
cIgmpFilterInfo = _CIgmpFilterInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2)
)
_CIgmpFilterTable_Object = MibTable
cIgmpFilterTable = _CIgmpFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cIgmpFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterTable.setDescription("This table contains entries that identify lists of IP Multicast groups for each profile configured on the device. Each entry contains a range of contiguous IP Multicast groups associated to a profile index. Multiple cIgmpFilterEntry may be associated with the same cIgmpFilterProfileIndex. All the cIgmpFilterEntry with the same profile index are subjected to the same IGMP filtering action as defined in cIgmpFilterProfileAction. Each profile index may be associated with zero or more interfaces through cIgmpFilterInterfaceIfIndex object in cIgmpFilterInterfaceTable. The maximum number of entries is determined by cIgmpFilterMaxProfiles.")
_CIgmpFilterEntry_Object = MibTableRow
cIgmpFilterEntry = _CIgmpFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 1, 1)
)
cIgmpFilterEntry.setIndexNames(
    (0, "CISCO-IGMP-FILTER-MIB", "cIgmpFilterProfileIndex"),
    (0, "CISCO-IGMP-FILTER-MIB", "cIgmpFilterStartAddressType"),
    (0, "CISCO-IGMP-FILTER-MIB", "cIgmpFilterStartAddress"),
)
if mibBuilder.loadTexts:
    cIgmpFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEntry.setDescription("An entry (conceptual row) in the cIgmpFilterTable. The creation, deletion or modification of an entry is controlled through the MIB objects defined under cIgmpFilterEditor group.")
_CIgmpFilterProfileIndex_Type = Unsigned32
_CIgmpFilterProfileIndex_Object = MibTableColumn
cIgmpFilterProfileIndex = _CIgmpFilterProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 1, 1, 1),
    _CIgmpFilterProfileIndex_Type()
)
cIgmpFilterProfileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIgmpFilterProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterProfileIndex.setDescription("Index identifying this entry.")
_CIgmpFilterStartAddressType_Type = InetAddressType
_CIgmpFilterStartAddressType_Object = MibTableColumn
cIgmpFilterStartAddressType = _CIgmpFilterStartAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 1, 1, 2),
    _CIgmpFilterStartAddressType_Type()
)
cIgmpFilterStartAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIgmpFilterStartAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterStartAddressType.setDescription("This object describes the type of Internet address used to determine the start address of IP multicast group for a profile.")


class _CIgmpFilterStartAddress_Type(InetAddress):
    """Custom type cIgmpFilterStartAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CIgmpFilterStartAddress_Type.__name__ = "InetAddress"
_CIgmpFilterStartAddress_Object = MibTableColumn
cIgmpFilterStartAddress = _CIgmpFilterStartAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 1, 1, 3),
    _CIgmpFilterStartAddress_Type()
)
cIgmpFilterStartAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cIgmpFilterStartAddress.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterStartAddress.setDescription("This object describes the start of the IP multicast group address of a contiguous range which will be subjected to filtering operation.")
_CIgmpFilterEndAddressType_Type = InetAddressType
_CIgmpFilterEndAddressType_Object = MibTableColumn
cIgmpFilterEndAddressType = _CIgmpFilterEndAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 1, 1, 4),
    _CIgmpFilterEndAddressType_Type()
)
cIgmpFilterEndAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIgmpFilterEndAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEndAddressType.setDescription("This object indicates the type of Internet address used to determine the end address of IP multicast group for a profile.")
_CIgmpFilterEndAddress_Type = InetAddress
_CIgmpFilterEndAddress_Object = MibTableColumn
cIgmpFilterEndAddress = _CIgmpFilterEndAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 1, 1, 5),
    _CIgmpFilterEndAddress_Type()
)
cIgmpFilterEndAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIgmpFilterEndAddress.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEndAddress.setDescription("This object indicates the end of the IP multicast group address of a contiguous range which will be subjected to filtering operation.")


class _CIgmpFilterProfileAction_Type(Integer32):
    """Custom type cIgmpFilterProfileAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("permit", 1),
          ("deny", 2))
    )


_CIgmpFilterProfileAction_Type.__name__ = "Integer32"
_CIgmpFilterProfileAction_Object = MibTableColumn
cIgmpFilterProfileAction = _CIgmpFilterProfileAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 1, 1, 6),
    _CIgmpFilterProfileAction_Type()
)
cIgmpFilterProfileAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIgmpFilterProfileAction.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterProfileAction.setDescription("This object defines the action for filtering IGMP reports for this profile. If the object is set to deny(2): then all IGMP reports associated to IP multicast groups included in the profile identified by cIgmpFilterInterfaceProfileIndex will be dropped. If the object is set to permit(1): then all IGMP reports associated to IP multicast groups not included in the profile identified by cIgmpFilterInterfaceProfileIndex will be dropped.")
_CIgmpFilterInterfaceTable_Object = MibTable
cIgmpFilterInterfaceTable = _CIgmpFilterInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cIgmpFilterInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterInterfaceTable.setDescription("This table contains the list of interfaces that can support IGMP filter feature.")
_CIgmpFilterInterfaceEntry_Object = MibTableRow
cIgmpFilterInterfaceEntry = _CIgmpFilterInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 2, 1)
)
cIgmpFilterInterfaceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cIgmpFilterInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterInterfaceEntry.setDescription("Each entry contains the configuration for associating the IGMP filter profile index with the interface. An entry is created for each of the IGMP filter capable interface on the system. The entry is removed on removal of corresponding interface from system.")


class _CIgmpFilterInterfaceProfileIndex_Type(Unsigned32):
    """Custom type cIgmpFilterInterfaceProfileIndex based on Unsigned32"""
    defaultValue = 0


_CIgmpFilterInterfaceProfileIndex_Type.__name__ = "Unsigned32"
_CIgmpFilterInterfaceProfileIndex_Object = MibTableColumn
cIgmpFilterInterfaceProfileIndex = _CIgmpFilterInterfaceProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 2, 2, 1, 1),
    _CIgmpFilterInterfaceProfileIndex_Type()
)
cIgmpFilterInterfaceProfileIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterInterfaceProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterInterfaceProfileIndex.setDescription("Specifies which IGMP filter profile applies to this interface. If the value of this MIB object matches the value of cIgmpFilterProfileIndex in cIgmpFilterTable, the corresponding profile configuration will apply to this interface. Agent returns inconsistentValue if this profile does not exist in cIgmpFilterTable. A value of zero indicates no profile is associated with corresponding interface. The filtering action on each interface is also defined by the associated profile.")
_CIgmpFilterEditor_ObjectIdentity = ObjectIdentity
cIgmpFilterEditor = _CIgmpFilterEditor_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3)
)
_CIgmpFilterEditSpinLock_Type = TestAndIncr
_CIgmpFilterEditSpinLock_Object = MibScalar
cIgmpFilterEditSpinLock = _CIgmpFilterEditSpinLock_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3, 1),
    _CIgmpFilterEditSpinLock_Type()
)
cIgmpFilterEditSpinLock.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterEditSpinLock.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEditSpinLock.setDescription("This object is used to facilitate modification of IGMP Filter Editor Group in the CISCO-IGMP-FILTER-MIB module by multiple managers. In particular, it is useful when modifying the value of the cIgmpFilterEditor object. The procedure for modifying the cIgmpFilterEditor object is as follows: 1. Retrieve the value of cIgmpFilterEditSpinLock and of object within cIgmpFilterEditor group. 2. Generate new values for 'writeable' objects in the cIgmpFilterEditor group except for cIgmpFilterEditSpinLock object. 3. Set the value of cIgmpFilterEditSpinLock to the retrieved value, and the value of objects in cIgmpFilterEditor to the new value. If the set fails for the cIgmpFilterEditSpinLock object, go back to step 1. The cIgmpFilterApplyStatus and cIgmpFilterEditSpinLock should be read together by NMS to make sure that the result is associated with its configuration request. To add/delete or modify a profile ( through cIgmpFilterEditor objects ) following procedure may be followed as an example.: 1. GET(cIgmpFilterEditSpinLock.0) and save in sValue. 2. SET(cIgmpFilterEditSpinLock.0 = sValue, cIgmpFilterEditProfileIndex.0 = validProfileNumber, cIgmpFilterEditStartAddress.0 = validStartAddress, cIgmpFilterEditEndAddress.0 = validEndAddress, cIgmpFilterEditOperation.0 = validOperation) 3. If the SET in step 2 is not successful go back to step 1. 4. If the SET in step 2 is successful, user should GET(cIgmpFilterEditSpinLock.0) and GET(cIgmpFilterApplyStatus.0) simultaneously. 5. The cIgmpFilterApplyStatus.0 reflects the outcome of step 2 only if cIgmpFilterEditSpinLock.0 = sValue + 1 or cIgmpFilterEditSpinLock.0 = 0 if sValue reaches value at which cIgmpFilterEditSpinLock wraps around.")
_CIgmpFilterEditProfileIndex_Type = Unsigned32
_CIgmpFilterEditProfileIndex_Object = MibScalar
cIgmpFilterEditProfileIndex = _CIgmpFilterEditProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3, 2),
    _CIgmpFilterEditProfileIndex_Type()
)
cIgmpFilterEditProfileIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterEditProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEditProfileIndex.setDescription("Buffer object to edit corresponding object cIgmpFilterProfileIndex in cIgmpFilterTable. Maximum value this object can be set to is determined by cIgmpFilterMaxProfiles object.")
_CIgmpFilterEditStartAddressType_Type = InetAddressType
_CIgmpFilterEditStartAddressType_Object = MibScalar
cIgmpFilterEditStartAddressType = _CIgmpFilterEditStartAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3, 3),
    _CIgmpFilterEditStartAddressType_Type()
)
cIgmpFilterEditStartAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterEditStartAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEditStartAddressType.setDescription("Buffer object to edit corresponding object cIgmpFilterStartAddressType in cIgmpFilterTable. This object describes the type of Internet address used to determine the start address of IP multicast group for a profile.")


class _CIgmpFilterEditStartAddress_Type(InetAddress):
    """Custom type cIgmpFilterEditStartAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CIgmpFilterEditStartAddress_Type.__name__ = "InetAddress"
_CIgmpFilterEditStartAddress_Object = MibScalar
cIgmpFilterEditStartAddress = _CIgmpFilterEditStartAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3, 4),
    _CIgmpFilterEditStartAddress_Type()
)
cIgmpFilterEditStartAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterEditStartAddress.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEditStartAddress.setDescription("Buffer object to edit corresponding object cIgmpFilterStartAddress in cIgmpFilterTable to establish start address of filtering range for a profile.")
_CIgmpFilterEditEndAddressType_Type = InetAddressType
_CIgmpFilterEditEndAddressType_Object = MibScalar
cIgmpFilterEditEndAddressType = _CIgmpFilterEditEndAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3, 5),
    _CIgmpFilterEditEndAddressType_Type()
)
cIgmpFilterEditEndAddressType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterEditEndAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEditEndAddressType.setDescription("Buffer object to edit corresponding object cIgmpFilterEndAddressType in cIgmpFilterTable. This object describes the type of Internet address used to determine the start address of IP multicast group for a profile.")
_CIgmpFilterEditEndAddress_Type = InetAddress
_CIgmpFilterEditEndAddress_Object = MibScalar
cIgmpFilterEditEndAddress = _CIgmpFilterEditEndAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3, 6),
    _CIgmpFilterEditEndAddress_Type()
)
cIgmpFilterEditEndAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterEditEndAddress.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEditEndAddress.setDescription("Buffer object to edit corresponding object cIgmpFilterEndAddress in cIgmpFilterTable to establish end address of filtering range for a profile.")


class _CIgmpFilterEditProfileAction_Type(Integer32):
    """Custom type cIgmpFilterEditProfileAction based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("permit", 1),
          ("deny", 2))
    )


_CIgmpFilterEditProfileAction_Type.__name__ = "Integer32"
_CIgmpFilterEditProfileAction_Object = MibScalar
cIgmpFilterEditProfileAction = _CIgmpFilterEditProfileAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3, 7),
    _CIgmpFilterEditProfileAction_Type()
)
cIgmpFilterEditProfileAction.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterEditProfileAction.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEditProfileAction.setDescription("Buffer object to edit corresponding object in cIgmpFilterTable to determine filtering action of each profile.")


class _CIgmpFilterEditOperation_Type(Integer32):
    """Custom type cIgmpFilterEditOperation based on Integer32"""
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
          ("add", 2),
          ("delete", 3),
          ("modify", 4))
    )


_CIgmpFilterEditOperation_Type.__name__ = "Integer32"
_CIgmpFilterEditOperation_Object = MibScalar
cIgmpFilterEditOperation = _CIgmpFilterEditOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3, 8),
    _CIgmpFilterEditOperation_Type()
)
cIgmpFilterEditOperation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cIgmpFilterEditOperation.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterEditOperation.setDescription("The function of this object is to allow user to apply the changes in cIgmpFilterEditor objects to cIgmpFilterTable. This object always has the value 'none' when read. When written each value causes the appropriate action: 'add' - tries to insert the information contained in cIgmpFilterEditor objects into cIgmpFilterTable. If the entry already exists in the table the 'add' fails. 'delete' - tries to delete corresponding entry from cIgmpFilterTable. If a user completely deletes a profile that has corresponding entries in the cIgmpFilterInterfaceTable, then all the interfaces mapped to corresponding profile will be cleared and set to zero. 'modify' - Mode of operation used to edit an entry in cIgmpFilterTable. If the corresponding entry does not exist, modify operation fails. This mode allows user to extend/truncate a contiguous filtered range, type of Internet addressing and filtering action for a profile. 'none' - no operation is performed.")


class _CIgmpFilterApplyStatus_Type(Integer32):
    """Custom type cIgmpFilterApplyStatus based on Integer32"""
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
        *(("someOtherError", 1),
          ("succeeded", 2),
          ("inconsistentEdit", 3),
          ("entryPresentError", 4),
          ("entryNotPresentError", 5))
    )


_CIgmpFilterApplyStatus_Type.__name__ = "Integer32"
_CIgmpFilterApplyStatus_Object = MibScalar
cIgmpFilterApplyStatus = _CIgmpFilterApplyStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 1, 3, 9),
    _CIgmpFilterApplyStatus_Type()
)
cIgmpFilterApplyStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cIgmpFilterApplyStatus.setStatus("current")
if mibBuilder.loadTexts:
    cIgmpFilterApplyStatus.setDescription("The current status of an 'add', 'delete' or 'modify' operation. If no apply is currently active, the status represented is that of the most recently completed 'add', 'delete' or 'modify' operation. The value of this objects indicates succeeded(2) state initially when no 'add', 'delete', 'modify' operation has been carried out. The possible values are: someOtherError - the 'add', 'delete' or 'modify' failed due to undefined error(s) in apply operation. (e.g., insufficient memory). succeeded - the 'add', 'delete' or 'modify' operation was successful. (This value is also used when no apply has been invoked since the last time the local system restarted.) inconsistentEdit - the 'add', 'delete' or 'modify' failed due to inconsistency of the data. entryPresentError - the 'add' operation failed as the corresponding entry already exists in cIgmpFilterTable. entryNotPresentError - the 'modify' operation failed as no corresponding entry exists in cIgmpFilterTable.")
_CiscoIgmpFilterMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIgmpFilterMIBConformance = _CiscoIgmpFilterMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 2)
)
_CiscoIgmpFilterMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIgmpFilterMIBCompliances = _CiscoIgmpFilterMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 2, 1)
)
_CiscoIgmpFilterMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIgmpFilterMIBGroups = _CiscoIgmpFilterMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 2, 2)
)

# Managed Objects groups

ciscoIgmpFilterGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 2, 2, 1)
)
ciscoIgmpFilterGlobalGroup.setObjects(
      *(("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEnable"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterMaxProfiles"))
)
if mibBuilder.loadTexts:
    ciscoIgmpFilterGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIgmpFilterGlobalGroup.setDescription("A collection of objects providing the configuration of IGMP filter for the system.")

ciscoIgmpFilterInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 2, 2, 2)
)
ciscoIgmpFilterInfoGroup.setObjects(
      *(("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEndAddressType"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEndAddress"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterProfileAction"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterInterfaceProfileIndex"))
)
if mibBuilder.loadTexts:
    ciscoIgmpFilterInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIgmpFilterInfoGroup.setDescription("A collection of objects providing the configuration of IGMP filter for the system.")

ciscoIgmpFilterEditorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 2, 2, 3)
)
ciscoIgmpFilterEditorGroup.setObjects(
      *(("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEditSpinLock"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEditProfileIndex"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEditStartAddressType"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEditStartAddress"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEditEndAddressType"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEditEndAddress"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEditProfileAction"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterEditOperation"),
        ("CISCO-IGMP-FILTER-MIB", "cIgmpFilterApplyStatus"))
)
if mibBuilder.loadTexts:
    ciscoIgmpFilterEditorGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIgmpFilterEditorGroup.setDescription("A collection of objects acting as a buffer to add/delete/modify the entries in read-only table cIgmpFilterTable.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIgmpFilterGolbalMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 2, 1, 1)
)
ciscoIgmpFilterGolbalMIBCompliance.setObjects(
      *(("CISCO-IGMP-FILTER-MIB", "ciscoIgmpFilterInfoGroup"),
        ("CISCO-IGMP-FILTER-MIB", "ciscoIgmpFilterEditorGroup"))
)
if mibBuilder.loadTexts:
    ciscoIgmpFilterGolbalMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIgmpFilterGolbalMIBCompliance.setDescription("The compliance statement for entities providing global control of action and implementing IGMP Filter MIB. OBJECT cIgmpFilterEditStartAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEditStartAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEditEndAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEditEndAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterStartAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterStartAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEndAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEndAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses.")

ciscoIgmpFilterGlobalMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 238, 2, 1, 2)
)
ciscoIgmpFilterGlobalMIBComplianceRev1.setObjects(
      *(("CISCO-IGMP-FILTER-MIB", "ciscoIgmpFilterGlobalGroup"),
        ("CISCO-IGMP-FILTER-MIB", "ciscoIgmpFilterInfoGroup"),
        ("CISCO-IGMP-FILTER-MIB", "ciscoIgmpFilterEditorGroup"))
)
if mibBuilder.loadTexts:
    ciscoIgmpFilterGlobalMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIgmpFilterGlobalMIBComplianceRev1.setDescription("The compliance statement for entities providing global control of action and implementing IGMP Filter MIB. OBJECT cIgmpFilterEditStartAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEditStartAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEditEndAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEditEndAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterStartAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterStartAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEndAddressType SYNTAX InetAddressType { ipv4(1) } DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT cIgmpFilterEndAddress SYNTAX InetAddress (SIZE(4)) DESCRIPTION An implementation is only required to support IPv4 addresses.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IGMP-FILTER-MIB",
    **{"ciscoIGMPFilterMIB": ciscoIGMPFilterMIB,
       "ciscoIgmpFilterMIBObjects": ciscoIgmpFilterMIBObjects,
       "cIgmpFilterGeneral": cIgmpFilterGeneral,
       "cIgmpFilterEnable": cIgmpFilterEnable,
       "cIgmpFilterMaxProfiles": cIgmpFilterMaxProfiles,
       "cIgmpFilterInfo": cIgmpFilterInfo,
       "cIgmpFilterTable": cIgmpFilterTable,
       "cIgmpFilterEntry": cIgmpFilterEntry,
       "cIgmpFilterProfileIndex": cIgmpFilterProfileIndex,
       "cIgmpFilterStartAddressType": cIgmpFilterStartAddressType,
       "cIgmpFilterStartAddress": cIgmpFilterStartAddress,
       "cIgmpFilterEndAddressType": cIgmpFilterEndAddressType,
       "cIgmpFilterEndAddress": cIgmpFilterEndAddress,
       "cIgmpFilterProfileAction": cIgmpFilterProfileAction,
       "cIgmpFilterInterfaceTable": cIgmpFilterInterfaceTable,
       "cIgmpFilterInterfaceEntry": cIgmpFilterInterfaceEntry,
       "cIgmpFilterInterfaceProfileIndex": cIgmpFilterInterfaceProfileIndex,
       "cIgmpFilterEditor": cIgmpFilterEditor,
       "cIgmpFilterEditSpinLock": cIgmpFilterEditSpinLock,
       "cIgmpFilterEditProfileIndex": cIgmpFilterEditProfileIndex,
       "cIgmpFilterEditStartAddressType": cIgmpFilterEditStartAddressType,
       "cIgmpFilterEditStartAddress": cIgmpFilterEditStartAddress,
       "cIgmpFilterEditEndAddressType": cIgmpFilterEditEndAddressType,
       "cIgmpFilterEditEndAddress": cIgmpFilterEditEndAddress,
       "cIgmpFilterEditProfileAction": cIgmpFilterEditProfileAction,
       "cIgmpFilterEditOperation": cIgmpFilterEditOperation,
       "cIgmpFilterApplyStatus": cIgmpFilterApplyStatus,
       "ciscoIgmpFilterMIBConformance": ciscoIgmpFilterMIBConformance,
       "ciscoIgmpFilterMIBCompliances": ciscoIgmpFilterMIBCompliances,
       "ciscoIgmpFilterGolbalMIBCompliance": ciscoIgmpFilterGolbalMIBCompliance,
       "ciscoIgmpFilterGlobalMIBComplianceRev1": ciscoIgmpFilterGlobalMIBComplianceRev1,
       "ciscoIgmpFilterMIBGroups": ciscoIgmpFilterMIBGroups,
       "ciscoIgmpFilterGlobalGroup": ciscoIgmpFilterGlobalGroup,
       "ciscoIgmpFilterInfoGroup": ciscoIgmpFilterInfoGroup,
       "ciscoIgmpFilterEditorGroup": ciscoIgmpFilterEditorGroup}
)
