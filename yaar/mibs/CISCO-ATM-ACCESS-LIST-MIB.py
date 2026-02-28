# SNMP MIB module (CISCO-ATM-ACCESS-LIST-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-ACCESS-LIST-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:50 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoAtmAccessListMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 67)
)
if mibBuilder.loadTexts:
    ciscoAtmAccessListMIB.setRevisions(
        ("1996-11-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAtmAccessListMIB.setLastUpdated("9611100000Z")
if mibBuilder.loadTexts:
    ciscoAtmAccessListMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmAccessListMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmAccessListMIB.setDescription("A cisco ATM access list mib module.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoAtmAddressTemplate(DisplayString):
    status = "current"
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 70),
    )

    if mibBuilder.loadTexts:
        description = "A NSAP address or address template string. If it only contains hexadecimal digits, 20-octet long, it represents a single NSAP address. For example, 47.0091.8100.0000.0060.3e5b.7201.4000.0c is an NSAP address with no wild cards. If it contains one or more wild-card characters, it then represents multiple NSAP addresses as follows. An ellipsis ... matches any number of leading or trailing hexadecimal digits. For example, 12.8344... will match any address that starts with 12.8344 and ...0201.01 will match any address that ends with 0201.01. An asterisk * can be used to match any single 4-bit nibble in an address string. For example, in 47.8*9*1200000000603E5B7201.00603E5B7201.00 the 2nd nibble of the 2nd most significant byte and 2nd nibble of 3rd most significant byte will match any 4bit nibble value. An asterisk (*) enclosed by a pair of parentheses, can also be used to match any binary bit (0 or 1) in a 4-bit nibble. For example, in ...92(1*0*)8.01 the asterisk within parentheses will match either binary values 0 and 1."


# MIB Managed Objects in the order of their OIDs

_CiscoAtmAccessListMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmAccessListMIBObjects = _CiscoAtmAccessListMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1)
)
_CiscoAtmAddressTemplate_ObjectIdentity = ObjectIdentity
ciscoAtmAddressTemplate = _CiscoAtmAddressTemplate_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 1)
)
_CiscoAtmAddressTemplateTable_Object = MibTable
ciscoAtmAddressTemplateTable = _CiscoAtmAddressTemplateTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoAtmAddressTemplateTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmAddressTemplateTable.setDescription("The ATM address template alias Table. Entries in this table can be created and deleted by setting the atmAddressTemplateRowStatus object to appropriate values. Existing rows can be modified when the row is active. Entries in this table can be created/modified/ deleted through the commands provided by CLI also.")
_CiscoAtmAddressTemplateEntry_Object = MibTableRow
ciscoAtmAddressTemplateEntry = _CiscoAtmAddressTemplateEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 1, 1, 1)
)
ciscoAtmAddressTemplateEntry.setIndexNames(
    (0, "CISCO-ATM-ACCESS-LIST-MIB", "atmAddressAliasName"),
)
if mibBuilder.loadTexts:
    ciscoAtmAddressTemplateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmAddressTemplateEntry.setDescription(" An entry in the address template table.")


class _AtmAddressAliasName_Type(DisplayString):
    """Custom type atmAddressAliasName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 30),
    )


_AtmAddressAliasName_Type.__name__ = "DisplayString"
_AtmAddressAliasName_Object = MibTableColumn
atmAddressAliasName = _AtmAddressAliasName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 1, 1, 1, 1),
    _AtmAddressAliasName_Type()
)
atmAddressAliasName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAddressAliasName.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressAliasName.setDescription("The alias name for an ATM address template.")
_AtmAddressTemplate_Type = CiscoAtmAddressTemplate
_AtmAddressTemplate_Object = MibTableColumn
atmAddressTemplate = _AtmAddressTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 1, 1, 1, 2),
    _AtmAddressTemplate_Type()
)
atmAddressTemplate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressTemplate.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressTemplate.setDescription("The Address Template to be aliased.")
_AtmAddressTemplateRowStatus_Type = RowStatus
_AtmAddressTemplateRowStatus_Object = MibTableColumn
atmAddressTemplateRowStatus = _AtmAddressTemplateRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 1, 1, 1, 3),
    _AtmAddressTemplateRowStatus_Type()
)
atmAddressTemplateRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressTemplateRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressTemplateRowStatus.setDescription("To create, delete, read and write a row. Entries in this table can be modified on the fly. For example, value of atmAddressTemplateObject can be changed even when the corresponding atmAddressTemplateRowStatus object indicates that the row is active.")
_CiscoAtmAddressFilter_ObjectIdentity = ObjectIdentity
ciscoAtmAddressFilter = _CiscoAtmAddressFilter_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2)
)
_CiscoAtmAddressFilterSetTable_Object = MibTable
ciscoAtmAddressFilterSetTable = _CiscoAtmAddressFilterSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoAtmAddressFilterSetTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmAddressFilterSetTable.setDescription("The ATM address filter set Table. Entries in this table can be created/deleted by setting the atmAddressFilterSetRowStatus object to appropriate values. Existing entries in this table can be modified on the fly. Entries in this table can be created/modified/deleted through the commands provided by the CLI also.")
_CiscoAtmAddressFilterSetEntry_Object = MibTableRow
ciscoAtmAddressFilterSetEntry = _CiscoAtmAddressFilterSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1)
)
ciscoAtmAddressFilterSetEntry.setIndexNames(
    (0, "CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetName"),
    (0, "CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetIndex"),
)
if mibBuilder.loadTexts:
    ciscoAtmAddressFilterSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmAddressFilterSetEntry.setDescription(" An entry in the address filter set table.")


class _AtmAddressFilterSetName_Type(DisplayString):
    """Custom type atmAddressFilterSetName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 30),
    )


_AtmAddressFilterSetName_Type.__name__ = "DisplayString"
_AtmAddressFilterSetName_Object = MibTableColumn
atmAddressFilterSetName = _AtmAddressFilterSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 1),
    _AtmAddressFilterSetName_Type()
)
atmAddressFilterSetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAddressFilterSetName.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetName.setDescription("The name for an ATM address filter set.")


class _AtmAddressFilterSetIndex_Type(Integer32):
    """Custom type atmAddressFilterSetIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_AtmAddressFilterSetIndex_Type.__name__ = "Integer32"
_AtmAddressFilterSetIndex_Object = MibTableColumn
atmAddressFilterSetIndex = _AtmAddressFilterSetIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 2),
    _AtmAddressFilterSetIndex_Type()
)
atmAddressFilterSetIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAddressFilterSetIndex.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetIndex.setDescription("The Index for a Filter in an ATM address filter set. The filters are matched in the ascending order of atmAddressFilterSetIndex. A filter with a lower atmAddressFilterSetIndex value is matched prior to a filter with a higher atmAddressFilterSetIndex value. The only exception to this rule are those address filters that specify all 20-bytes without using wildcards. These filters are matched before any other wildcard filter in a filter-set irrespective of the atmAddressFilterSetIndex value.")


class _AtmAddressFilterSetType_Type(Integer32):
    """Custom type atmAddressFilterSetType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("addressFilter", 1),
          ("timeOfDayFilter", 2))
    )


_AtmAddressFilterSetType_Type.__name__ = "Integer32"
_AtmAddressFilterSetType_Object = MibTableColumn
atmAddressFilterSetType = _AtmAddressFilterSetType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 3),
    _AtmAddressFilterSetType_Type()
)
atmAddressFilterSetType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterSetType.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetType.setDescription("Indicates the type of a filter whether atm Address filter or a Time-of-day filter. If the value of this object is addressFilter(1) then the objects atmAddressFilterSetStartHour, atmAddressFilterSetStartMinute, atmAddressFilterSetEndHour and atmAddressFilterSetEndMinute shall contain only the default values and cannot be set to any other value. If the value of this object is timeOfDayFilter(2) then the object atmAddressFilterSetTemplate shall contain only the default value and cannot be set to any other value. If the value of this object is modified to timeOfDayFilter(2), for an existing addressFilter row, the corresponding atmAddressFilterSetTemplate object will be set to its default value automatically. If the value of this object is modified to addressFilter(1) for an existing timeOfDayFilter row, the corresponding objects atmAddressFilterSetStartHour, atmAddressFilterSetStartMinute, atmAddressFilterSetEndHour and atmAddressFilterSetEndMinute will be set to their default values automatically.")


class _AtmAddressFilterSetTemplate_Type(DisplayString):
    """Custom type atmAddressFilterSetTemplate based on DisplayString"""
    defaultValue = OctetString("...")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 70),
    )


_AtmAddressFilterSetTemplate_Type.__name__ = "DisplayString"
_AtmAddressFilterSetTemplate_Object = MibTableColumn
atmAddressFilterSetTemplate = _AtmAddressFilterSetTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 4),
    _AtmAddressFilterSetTemplate_Type()
)
atmAddressFilterSetTemplate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterSetTemplate.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetTemplate.setDescription("This is either an existing atmAddressAliasName, or an ATM address template, as described in the CiscoAtmAddressTemplate. If the value of this object matches an atmAddressAliasName in the ciscoAtmAddressTemplateTable, then the value of the corresponding atmAddressTemplate object will be used. And subsequent attempts to read this object will return the address-template instead of the alias name. Only if a such a match is not found in ciscoAtmAddressTemplateTable, an attempt can be made to interpret this object as a CiscoAtmAddressTemplate. The value of this object shall be '...' and cannot be set to any other value if a filter is of the type timeOfDayFilter")


class _AtmAddressFilterSetStartHour_Type(Integer32):
    """Custom type atmAddressFilterSetStartHour based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_AtmAddressFilterSetStartHour_Type.__name__ = "Integer32"
_AtmAddressFilterSetStartHour_Object = MibTableColumn
atmAddressFilterSetStartHour = _AtmAddressFilterSetStartHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 5),
    _AtmAddressFilterSetStartHour_Type()
)
atmAddressFilterSetStartHour.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterSetStartHour.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetStartHour.setDescription("Indicates the Hours portion of the Start time of a Time-of-day filter. If the value of atmAddressFilterSetType object is addressFilter, then this object cannot be set and shall only contain the default value")


class _AtmAddressFilterSetStartMinute_Type(Integer32):
    """Custom type atmAddressFilterSetStartMinute based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_AtmAddressFilterSetStartMinute_Type.__name__ = "Integer32"
_AtmAddressFilterSetStartMinute_Object = MibTableColumn
atmAddressFilterSetStartMinute = _AtmAddressFilterSetStartMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 6),
    _AtmAddressFilterSetStartMinute_Type()
)
atmAddressFilterSetStartMinute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterSetStartMinute.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetStartMinute.setDescription("Indicates the Minutes portion of the Start time of a Time-of-day filter. If the value of atmAddressFilterSetType object is addressFilter, then this object cannot be set and shall only contain the default value")


class _AtmAddressFilterSetEndHour_Type(Integer32):
    """Custom type atmAddressFilterSetEndHour based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 23),
    )


_AtmAddressFilterSetEndHour_Type.__name__ = "Integer32"
_AtmAddressFilterSetEndHour_Object = MibTableColumn
atmAddressFilterSetEndHour = _AtmAddressFilterSetEndHour_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 7),
    _AtmAddressFilterSetEndHour_Type()
)
atmAddressFilterSetEndHour.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterSetEndHour.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetEndHour.setDescription("Indicates the Hours portion of the End time of a Time-of-day filter. If the value of atmAddressFilterSetType object is addressFilter, then this object cannot be set and shall only contain the default value")


class _AtmAddressFilterSetEndMinute_Type(Integer32):
    """Custom type atmAddressFilterSetEndMinute based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 59),
    )


_AtmAddressFilterSetEndMinute_Type.__name__ = "Integer32"
_AtmAddressFilterSetEndMinute_Object = MibTableColumn
atmAddressFilterSetEndMinute = _AtmAddressFilterSetEndMinute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 8),
    _AtmAddressFilterSetEndMinute_Type()
)
atmAddressFilterSetEndMinute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterSetEndMinute.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetEndMinute.setDescription("Indicates the Minutes portion of the End time of a Time-of-day filter. If the value of atmAddressFilterSetType object is addressFilter, then this object cannot be set and shall only contain the default value")


class _AtmAddressFilterSetPermission_Type(Integer32):
    """Custom type atmAddressFilterSetPermission based on Integer32"""
    defaultValue = 1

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


_AtmAddressFilterSetPermission_Type.__name__ = "Integer32"
_AtmAddressFilterSetPermission_Object = MibTableColumn
atmAddressFilterSetPermission = _AtmAddressFilterSetPermission_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 9),
    _AtmAddressFilterSetPermission_Type()
)
atmAddressFilterSetPermission.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterSetPermission.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetPermission.setDescription("Indicates the action of a filter set (either permit or deny), when a specific ATM address matches with the atmAddressFilterSetTemplate defined in this address filter set in case of an addressFilter or when the current time falls in the interval specified by the atmAddressFilterSetStartHour, atmAddressFiltersetStartMinute, atmAddressFilterSetEndHour and atmAddressFiltersetEndMinute objects in case of a timeOfDayFilter.")
_AtmAddressFilterSetRowStatus_Type = RowStatus
_AtmAddressFilterSetRowStatus_Object = MibTableColumn
atmAddressFilterSetRowStatus = _AtmAddressFilterSetRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 1, 1, 10),
    _AtmAddressFilterSetRowStatus_Type()
)
atmAddressFilterSetRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterSetRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterSetRowStatus.setDescription("To create, delete, read and write a row. Entries in this table can be modified on the fly. For exmaple, atmAddressFilterSetTemplate object of an existing addressFilter can be modified even if the value of the corresponding atmAddressFilterSetRowStatus object indicates that the row is active.")
_CiscoAtmAddressFilterExpressionTable_Object = MibTable
ciscoAtmAddressFilterExpressionTable = _CiscoAtmAddressFilterExpressionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ciscoAtmAddressFilterExpressionTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmAddressFilterExpressionTable.setDescription("The ATM address filter expression table. Entries in this table can be created/deleted by setting the atmAddressFilterExpressionRowStatus object to appropriate values. Existing entries in this table cannot be modified on the fly. Before an existing active entry can be modified, it has to be brought to notInService by setting the corresponding atmAddressFilterExpressionRowStatus object to notInService. Entries in this table can also be created/modified/deleted through the commands provided by the CLI.")
_CiscoAtmAddressFilterExpressionEntry_Object = MibTableRow
ciscoAtmAddressFilterExpressionEntry = _CiscoAtmAddressFilterExpressionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 2, 1)
)
ciscoAtmAddressFilterExpressionEntry.setIndexNames(
    (0, "CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterExpressionName"),
)
if mibBuilder.loadTexts:
    ciscoAtmAddressFilterExpressionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmAddressFilterExpressionEntry.setDescription(" An entry in the address filter expression table.")


class _AtmAddressFilterExpressionName_Type(DisplayString):
    """Custom type atmAddressFilterExpressionName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 30),
    )


_AtmAddressFilterExpressionName_Type.__name__ = "DisplayString"
_AtmAddressFilterExpressionName_Object = MibTableColumn
atmAddressFilterExpressionName = _AtmAddressFilterExpressionName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 2, 1, 1),
    _AtmAddressFilterExpressionName_Type()
)
atmAddressFilterExpressionName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionName.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionName.setDescription("The name for an ATM address filter expression.")


class _AtmAddressFilterExpressionQualifier1_Type(Integer32):
    """Custom type atmAddressFilterExpressionQualifier1 based on Integer32"""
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
        *(("source", 1),
          ("destination", 2),
          ("none", 3))
    )


_AtmAddressFilterExpressionQualifier1_Type.__name__ = "Integer32"
_AtmAddressFilterExpressionQualifier1_Object = MibTableColumn
atmAddressFilterExpressionQualifier1 = _AtmAddressFilterExpressionQualifier1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 2, 1, 2),
    _AtmAddressFilterExpressionQualifier1_Type()
)
atmAddressFilterExpressionQualifier1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionQualifier1.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionQualifier1.setDescription("This object indicates the ATM filter set specified by the atmAddressFilterExpressionTerm1 should be applied to either the source (calling party) or destination (called party) ATM address. atmAddressFilterExpressionQualifier1 shall be none(3) if atmAddressFilterExpressionTerm1 is a Filter Expression or a timeOfDayFilter. The value of this object can be modified for an existing row only after placing that row notInService by setting the corresponding atmAddressFilterExpressionRowStatus object to notInService(2).")


class _AtmAddressFilterExpressionTerm1_Type(DisplayString):
    """Custom type atmAddressFilterExpressionTerm1 based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 30),
    )


_AtmAddressFilterExpressionTerm1_Type.__name__ = "DisplayString"
_AtmAddressFilterExpressionTerm1_Object = MibTableColumn
atmAddressFilterExpressionTerm1 = _AtmAddressFilterExpressionTerm1_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 2, 1, 3),
    _AtmAddressFilterExpressionTerm1_Type()
)
atmAddressFilterExpressionTerm1.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionTerm1.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionTerm1.setDescription("This object is the name of the first ATM address filter set or ATM address filter expression used in the logical expression. The value of this object can only be either an already existing atmAddressFilterSetName whose row is already active in the ciscoAtmAddressFilterSetTable or an atmAddressFilterExpressionName whose row is already active in the ciscoAtmAddressFilterExpressionTable. When the reference that this object is pointing to gets deleted out from under it, this object may have a value that does not exist in both ciscoAtmAddressFilterSetTable and ciscoAtmAddressFilterExpressionTable and the expression will be evaluated as if the deleted filter resulted in a match with a permission of 'permit'. The value of this object can be modified for an existing row only after placing that row notInService by setting the corresponding atmAddressFilterExpressionRowStatus object to notInService.")


class _AtmAddressFilterExpressionQualifier2_Type(Integer32):
    """Custom type atmAddressFilterExpressionQualifier2 based on Integer32"""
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
        *(("source", 1),
          ("destination", 2),
          ("none", 3))
    )


_AtmAddressFilterExpressionQualifier2_Type.__name__ = "Integer32"
_AtmAddressFilterExpressionQualifier2_Object = MibTableColumn
atmAddressFilterExpressionQualifier2 = _AtmAddressFilterExpressionQualifier2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 2, 1, 4),
    _AtmAddressFilterExpressionQualifier2_Type()
)
atmAddressFilterExpressionQualifier2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionQualifier2.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionQualifier2.setDescription("Indicates the ATM filter set or filter expression specified by the atmAddressFilterExpressionTerm2 should be applied to either the source (calling party) or destination (called party) ATM address. It is not used if the logical operator is NOT. atmAddressFilterExpressionQualifier2 shall be none(3) if atmAddressFilterExpressionTerm2 is a Filter Expression or timeOfDayFilter. The value of this object can be modified for an existing row only after placing the row notInService by setting the corresponding atmAddressFilterExpressionRowStatus object to notInService(2).")


class _AtmAddressFilterExpressionTerm2_Type(DisplayString):
    """Custom type atmAddressFilterExpressionTerm2 based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 30),
    )


_AtmAddressFilterExpressionTerm2_Type.__name__ = "DisplayString"
_AtmAddressFilterExpressionTerm2_Object = MibTableColumn
atmAddressFilterExpressionTerm2 = _AtmAddressFilterExpressionTerm2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 2, 1, 5),
    _AtmAddressFilterExpressionTerm2_Type()
)
atmAddressFilterExpressionTerm2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionTerm2.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionTerm2.setDescription("The name of the second ATM address filter set or ATM address filter expression used in the logical expression. The value of this object can only be either an existing atmAddressFilterSetName whose row is already active in the ciscoAtmAddressFilterSetTable or an existing atmAddressFilterExpressionName whose row is already active in the ciscoAtmAddressFilterExpressionTable. The value of this object shall be null if the value of corresponding atmAddressFilterExpressionOperator object is not(4) or none(5). When the reference that this object is pointing to gets deleted out from under it, this object may have a value that does not exist in both ciscoAtmAddressFilterExpressionTable and ciscoAtmAddressFilterSetTable and the expression will be evaluated as if the deleted filter resulted in a match with a permission of 'permit'. The value of this object can be modified for an existing row only after placing that row notInService by setting the respective atmAddressFilterExpressionRowStatus object to the value notInService.")


class _AtmAddressFilterExpressionOperator_Type(Integer32):
    """Custom type atmAddressFilterExpressionOperator based on Integer32"""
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
        *(("and", 1),
          ("or", 2),
          ("xor", 3),
          ("not", 4),
          ("none", 5))
    )


_AtmAddressFilterExpressionOperator_Type.__name__ = "Integer32"
_AtmAddressFilterExpressionOperator_Object = MibTableColumn
atmAddressFilterExpressionOperator = _AtmAddressFilterExpressionOperator_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 2, 1, 6),
    _AtmAddressFilterExpressionOperator_Type()
)
atmAddressFilterExpressionOperator.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionOperator.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionOperator.setDescription("The logical operator to be applied to the associated ATM address filter logical expression. The value of this object can be modified for an existing row only after placing that row notInService by setting the corresponding atmAddressFilterExpressionRowStatus object to the value notInService.")
_AtmAddressFilterExpressionRowStatus_Type = RowStatus
_AtmAddressFilterExpressionRowStatus_Object = MibTableColumn
atmAddressFilterExpressionRowStatus = _AtmAddressFilterExpressionRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 2, 2, 1, 7),
    _AtmAddressFilterExpressionRowStatus_Type()
)
atmAddressFilterExpressionRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    atmAddressFilterExpressionRowStatus.setDescription("To create, delete, read and write a row. Existing entries in this table that are active cannot be modified on the fly. Before an existing entry in this table that is active can be modified, the corresponding atmAddressFilterExpressionRowStatus object has to be set to notInService.")
_CiscoAtmAccessGroup_ObjectIdentity = ObjectIdentity
ciscoAtmAccessGroup = _CiscoAtmAccessGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 3)
)
_CiscoAtmAccessGroupTable_Object = MibTable
ciscoAtmAccessGroupTable = _CiscoAtmAccessGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoAtmAccessGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmAccessGroupTable.setDescription("The ATM access group Table. This table shall only include interfaces whose ifType is atm(37) or logicalAtm(80). Entries in this table can be modified through the commands provided by the CLI also.")
_CiscoAtmAccessGroupEntry_Object = MibTableRow
ciscoAtmAccessGroupEntry = _CiscoAtmAccessGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 3, 1, 1)
)
ciscoAtmAccessGroupEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ciscoAtmAccessGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmAccessGroupEntry.setDescription("An entry in the ATM access group table. This table shall only include interfaces whose ifType is atm(37) or logicalAtm(80)")


class _AtmInboundAccessGroupName_Type(DisplayString):
    """Custom type atmInboundAccessGroupName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 30),
    )


_AtmInboundAccessGroupName_Type.__name__ = "DisplayString"
_AtmInboundAccessGroupName_Object = MibTableColumn
atmInboundAccessGroupName = _AtmInboundAccessGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 3, 1, 1, 1),
    _AtmInboundAccessGroupName_Type()
)
atmInboundAccessGroupName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmInboundAccessGroupName.setStatus("current")
if mibBuilder.loadTexts:
    atmInboundAccessGroupName.setDescription("The name of an ATM address filter set or expression used for access control for inbound call on the associated interface.")


class _AtmOutboundAccessGroupName_Type(DisplayString):
    """Custom type atmOutboundAccessGroupName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 30),
    )


_AtmOutboundAccessGroupName_Type.__name__ = "DisplayString"
_AtmOutboundAccessGroupName_Object = MibTableColumn
atmOutboundAccessGroupName = _AtmOutboundAccessGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 1, 3, 1, 1, 2),
    _AtmOutboundAccessGroupName_Type()
)
atmOutboundAccessGroupName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    atmOutboundAccessGroupName.setStatus("current")
if mibBuilder.loadTexts:
    atmOutboundAccessGroupName.setDescription("The name of an ATM address filter set or expression used for access control for outbound call on the associated interface.")
_CiscoAtmAccessListMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmAccessListMIBConformance = _CiscoAtmAccessListMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 3)
)
_CiscoAtmAccessListMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmAccessListMIBCompliances = _CiscoAtmAccessListMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 3, 1)
)
_CiscoAtmAccessListMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmAccessListMIBGroups = _CiscoAtmAccessListMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 3, 2)
)

# Managed Objects groups

ciscoAtmAccessListMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 3, 2, 1)
)
ciscoAtmAccessListMIBGroup.setObjects(
      *(("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressTemplate"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressTemplateRowStatus"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetType"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetTemplate"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetStartHour"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetStartMinute"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetEndHour"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetEndMinute"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetPermission"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterSetRowStatus"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterExpressionQualifier1"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterExpressionTerm1"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterExpressionQualifier2"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterExpressionTerm2"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterExpressionOperator"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmAddressFilterExpressionRowStatus"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmInboundAccessGroupName"),
        ("CISCO-ATM-ACCESS-LIST-MIB", "atmOutboundAccessGroupName"))
)
if mibBuilder.loadTexts:
    ciscoAtmAccessListMIBGroup.setStatus("current")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAtmAccessListMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 67, 3, 1, 1)
)
ciscoAtmAccessListMIBCompliance.setObjects(
    ("CISCO-ATM-ACCESS-LIST-MIB", "ciscoAtmAccessListMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoAtmAccessListMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmAccessListMIBCompliance.setDescription("The compliance statement for the Cisco ATM access list group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-ACCESS-LIST-MIB",
    **{"CiscoAtmAddressTemplate": CiscoAtmAddressTemplate,
       "ciscoAtmAccessListMIB": ciscoAtmAccessListMIB,
       "ciscoAtmAccessListMIBObjects": ciscoAtmAccessListMIBObjects,
       "ciscoAtmAddressTemplate": ciscoAtmAddressTemplate,
       "ciscoAtmAddressTemplateTable": ciscoAtmAddressTemplateTable,
       "ciscoAtmAddressTemplateEntry": ciscoAtmAddressTemplateEntry,
       "atmAddressAliasName": atmAddressAliasName,
       "atmAddressTemplate": atmAddressTemplate,
       "atmAddressTemplateRowStatus": atmAddressTemplateRowStatus,
       "ciscoAtmAddressFilter": ciscoAtmAddressFilter,
       "ciscoAtmAddressFilterSetTable": ciscoAtmAddressFilterSetTable,
       "ciscoAtmAddressFilterSetEntry": ciscoAtmAddressFilterSetEntry,
       "atmAddressFilterSetName": atmAddressFilterSetName,
       "atmAddressFilterSetIndex": atmAddressFilterSetIndex,
       "atmAddressFilterSetType": atmAddressFilterSetType,
       "atmAddressFilterSetTemplate": atmAddressFilterSetTemplate,
       "atmAddressFilterSetStartHour": atmAddressFilterSetStartHour,
       "atmAddressFilterSetStartMinute": atmAddressFilterSetStartMinute,
       "atmAddressFilterSetEndHour": atmAddressFilterSetEndHour,
       "atmAddressFilterSetEndMinute": atmAddressFilterSetEndMinute,
       "atmAddressFilterSetPermission": atmAddressFilterSetPermission,
       "atmAddressFilterSetRowStatus": atmAddressFilterSetRowStatus,
       "ciscoAtmAddressFilterExpressionTable": ciscoAtmAddressFilterExpressionTable,
       "ciscoAtmAddressFilterExpressionEntry": ciscoAtmAddressFilterExpressionEntry,
       "atmAddressFilterExpressionName": atmAddressFilterExpressionName,
       "atmAddressFilterExpressionQualifier1": atmAddressFilterExpressionQualifier1,
       "atmAddressFilterExpressionTerm1": atmAddressFilterExpressionTerm1,
       "atmAddressFilterExpressionQualifier2": atmAddressFilterExpressionQualifier2,
       "atmAddressFilterExpressionTerm2": atmAddressFilterExpressionTerm2,
       "atmAddressFilterExpressionOperator": atmAddressFilterExpressionOperator,
       "atmAddressFilterExpressionRowStatus": atmAddressFilterExpressionRowStatus,
       "ciscoAtmAccessGroup": ciscoAtmAccessGroup,
       "ciscoAtmAccessGroupTable": ciscoAtmAccessGroupTable,
       "ciscoAtmAccessGroupEntry": ciscoAtmAccessGroupEntry,
       "atmInboundAccessGroupName": atmInboundAccessGroupName,
       "atmOutboundAccessGroupName": atmOutboundAccessGroupName,
       "ciscoAtmAccessListMIBConformance": ciscoAtmAccessListMIBConformance,
       "ciscoAtmAccessListMIBCompliances": ciscoAtmAccessListMIBCompliances,
       "ciscoAtmAccessListMIBCompliance": ciscoAtmAccessListMIBCompliance,
       "ciscoAtmAccessListMIBGroups": ciscoAtmAccessListMIBGroups,
       "ciscoAtmAccessListMIBGroup": ciscoAtmAccessListMIBGroup}
)
